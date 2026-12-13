"""Local Open Source Hub service: catalog, downloads, progress and safe file management."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import threading
import uuid
from datetime import datetime, timezone
from pathlib import Path

from .resources import DOWNLOAD_ROOT, RESOURCE_ID, load_catalog

_PROGRESS = re.compile(r"([0-9]{1,3})%")


class HubService:
    """Manage catalog and app-owned downloads without installing or executing source."""

    def __init__(self, root: Path = DOWNLOAD_ROOT):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self._catalog = load_catalog()
        self._by_id = {item["id"]: item for item in self._catalog}
        self._lock = threading.RLock()
        self._jobs = {}
        self._active_resources = set()

    def search(self, query: str = "", category: str = "all"):
        needle = query.strip().casefold()
        rows = []
        for item in self._catalog:
            if category not in ("", "all") and item.get("category") != category:
                continue
            searchable = " ".join((
                item.get("name", ""), item.get("purpose", ""),
                item.get("category", ""), item.get("id", ""),
                " ".join(item.get("platform", [])),
            )).casefold()
            if needle and needle not in searchable:
                continue
            rows.append({key: item.get(key) for key in (
                "id", "name", "category", "kind", "platform", "project_page",
                "license_status", "size_warning", "purpose"
            )})
        return rows

    def categories(self):
        return sorted({item.get("category", "other") for item in self._catalog})

    def _destination(self, resource_id: str) -> Path:
        if not isinstance(resource_id, str) or not RESOURCE_ID.fullmatch(resource_id):
            raise ValueError("Invalid resource id")
        if resource_id not in self._by_id:
            raise ValueError("Unknown resource id")
        candidate = self.root / resource_id
        if candidate.is_symlink():
            raise ValueError("Refusing to follow a symbolic-link download path")
        destination = candidate.resolve()
        if destination.parent != self.root:
            raise ValueError("Unsafe download destination")
        return destination

    def start_download(self, resource_id: str):
        destination = self._destination(resource_id)
        item = self._by_id[resource_id]
        with self._lock:
            if destination.exists() or resource_id in self._active_resources:
                raise FileExistsError("This project is already present or downloading")
            self._active_resources.add(resource_id)
        job_id = uuid.uuid4().hex
        job = {
            "id": job_id, "resource_id": resource_id, "name": item["name"],
            "status": "queued", "progress": 0, "message": "Waiting to start",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "process": None, "cancel_requested": False,
        }
        with self._lock:
            self._jobs[job_id] = job
        thread = threading.Thread(target=self._run_download, args=(job_id,), daemon=True)
        job["thread"] = thread
        thread.start()
        return self.job_status(job_id)

    def _run_download(self, job_id: str):
        with self._lock:
            job = self._jobs[job_id]
            item = self._by_id[job["resource_id"]]
            destination = self._destination(job["resource_id"])
            job["status"] = "downloading"
            job["message"] = "Connecting to upstream repository"
        process = None
        try:
            process = subprocess.Popen(
                ["git", "clone", "--progress", "--depth", "1",
                 "--no-recurse-submodules", item["repository"], str(destination)],
                stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                text=True, bufsize=1,
            )
            with self._lock:
                job["process"] = process
                cancel_immediately = job["cancel_requested"]
            if cancel_immediately and process.poll() is None:
                process.terminate()
            assert process.stderr is not None
            for line in process.stderr:
                with self._lock:
                    if job["cancel_requested"]:
                        break
                    match = _PROGRESS.search(line)
                    if match:
                        job["progress"] = min(99, int(match.group(1)))
                        job["message"] = line.strip()[-180:] or "Downloading source"
                    elif line.strip():
                        job["message"] = line.strip()[-180:]
            if job["cancel_requested"]:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
                raise InterruptedError("Download cancelled by user")
            return_code = process.wait()
            if return_code != 0:
                raise RuntimeError("Git clone failed; check network access and upstream availability")
            commit = subprocess.run(
                ["git", "-C", str(destination), "rev-parse", "HEAD"],
                check=True, capture_output=True, text=True, timeout=30,
            ).stdout.strip()
            if not re.fullmatch(r"[0-9a-fA-F]{40,64}", commit):
                raise RuntimeError("Git returned an invalid commit identifier")
            provenance = {
                "resource_id": job["resource_id"],
                "repository": item["repository"],
                "project_page": item["project_page"],
                "commit": commit,
                "download_method": "git clone --progress --depth 1 --no-recurse-submodules",
                "license_status": item["license_status"],
                "note": "Source downloaded only. No build, install, execution, security audit, or license clearance is implied."
            }
            (destination / "OPENSOURCE_HUB_PROVENANCE.json").write_text(
                json.dumps(provenance, indent=2) + chr(10), encoding="utf-8"
            )
            with self._lock:
                job.update(status="complete", progress=100, message="Download verified; source only",
                           commit=commit, path=str(destination))
        except InterruptedError:
            with self._lock:
                job.update(status="cancelled", message="Download cancelled")
        except FileNotFoundError:
            with self._lock:
                job.update(status="failed", message="Git is not installed on this device")
        except Exception as exc:
            with self._lock:
                job.update(status="failed", message=str(exc)[:240])
        finally:
            with self._lock:
                job["process"] = None
                cancelled_or_failed = job["status"] in ("cancelled", "failed")
                self._active_resources.discard(job["resource_id"])
            if cancelled_or_failed and destination.exists():
                shutil.rmtree(destination, ignore_errors=True)

    def job_status(self, job_id: str):
        with self._lock:
            job = self._jobs.get(job_id)
            if job is None:
                raise KeyError("Unknown download job")
            return {key: job.get(key) for key in (
                "id", "resource_id", "name", "status", "progress", "message",
                "created_at", "commit", "path"
            )}

    def cancel_download(self, job_id: str):
        with self._lock:
            job = self._jobs.get(job_id)
            if job is None:
                raise KeyError("Unknown download job")
            if job["status"] in ("complete", "failed", "cancelled"):
                return self.job_status(job_id)
            job["cancel_requested"] = True
            process = job.get("process")
            if process and process.poll() is None:
                process.terminate()
        return self.job_status(job_id)

    @staticmethod
    def _tree_size(path: Path):
        total = 0
        for base, dirs, files in os.walk(path, followlinks=False):
            dirs[:] = [d for d in dirs if not (Path(base) / d).is_symlink()]
            for filename in files:
                file_path = Path(base) / filename
                try:
                    if not file_path.is_symlink():
                        total += file_path.stat().st_size
                except OSError:
                    pass
        return total

    def downloads(self):
        rows = []
        for resource_id, item in self._by_id.items():
            if (self.root / resource_id).is_symlink():
                continue
            path = self._destination(resource_id)
            manifest = path / "OPENSOURCE_HUB_PROVENANCE.json"
            if not path.is_dir() or not manifest.is_file():
                continue
            try:
                provenance = json.loads(manifest.read_text(encoding="utf-8"))
                if provenance.get("resource_id") != resource_id:
                    continue
            except (OSError, ValueError):
                continue
            rows.append({
                "id": resource_id, "name": item["name"], "path": str(path),
                "size_bytes": self._tree_size(path), "commit": provenance.get("commit"),
                "license_status": provenance.get("license_status"),
            })
        return rows

    def storage(self):
        usage = shutil.disk_usage(self.root)
        return {"root": str(self.root), "total_bytes": usage.total,
                "used_bytes": usage.used, "free_bytes": usage.free}

    def delete_download(self, resource_id: str):
        path = self._destination(resource_id)
        manifest = path / "OPENSOURCE_HUB_PROVENANCE.json"
        if not path.is_dir() or not manifest.is_file():
            raise FileNotFoundError("Managed download not found; refusing to remove an unverified folder")
        provenance = json.loads(manifest.read_text(encoding="utf-8"))
        if provenance.get("resource_id") != resource_id:
            raise ValueError("Provenance mismatch; refusing deletion")
        shutil.rmtree(path)
        return {"status": "deleted", "resource_id": resource_id}
