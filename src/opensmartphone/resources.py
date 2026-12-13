"""Curated upstream source downloads. Clones repositories; never installs or executes them."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlparse

CATALOG = Path(__file__).resolve().parents[2] / "data" / "resources" / "catalog.json"
DOWNLOAD_ROOT = Path("downloads") / "resources"
ALLOWED_HOSTS = {"github.com", "gitlab.com", "gitlab.gnome.org"}
RESOURCE_ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,63}$")


def load_catalog(path=CATALOG):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or not isinstance(data.get("resources"), list):
        raise ValueError("Unsupported resource catalog schema")
    seen = set()
    for item in data["resources"]:
        rid = item.get("id", "")
        parsed = urlparse(item.get("repository", ""))
        if not RESOURCE_ID.fullmatch(rid) or rid in seen:
            raise ValueError("Invalid or duplicate resource id")
        if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
            raise ValueError(f"Unapproved repository URL for {rid}")
        if not parsed.path.endswith(".git") or parsed.query or parsed.fragment:
            raise ValueError(f"Invalid repository URL for {rid}")
        seen.add(rid)
    return data["resources"]


def list_resources():
    return [
        {key: item.get(key) for key in ("id", "name", "category", "kind", "platform", "project_page", "license_status", "size_warning", "purpose")}
        for item in load_catalog()
    ]


def download_resource(resource_id, root=DOWNLOAD_ROOT, timeout=900):
    if not RESOURCE_ID.fullmatch(resource_id):
        raise ValueError("Invalid resource id")
    item = next((x for x in load_catalog() if x["id"] == resource_id), None)
    if item is None:
        raise ValueError(f"Unknown resource id: {resource_id}")
    root = Path(root).resolve()
    root.mkdir(parents=True, exist_ok=True)
    destination = (root / resource_id).resolve()
    if destination.parent != root:
        raise ValueError("Unsafe destination")
    if destination.exists():
        raise FileExistsError(f"Destination already exists: {destination}")
    try:
        result = subprocess.run(
            ["git", "clone", "--depth", "1", "--no-recurse-submodules", item["repository"], str(destination)],
            check=True, capture_output=True, text=True, timeout=timeout,
        )
        commit = subprocess.run(
            ["git", "-C", str(destination), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True, timeout=30,
        ).stdout.strip()
    except FileNotFoundError as exc:
        raise RuntimeError("git is not installed") from exc
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError("Repository download timed out; remove any incomplete destination before retrying") from exc
    except subprocess.CalledProcessError as exc:
        raise RuntimeError((exc.stderr or exc.stdout or "git clone failed")[-2000:]) from exc
    provenance = {
        "resource_id": resource_id,
        "repository": item["repository"],
        "project_page": item["project_page"],
        "commit": commit,
        "download_method": "git clone --depth 1 --no-recurse-submodules",
        "license_status": item["license_status"],
        "note": "Source downloaded only. No build, install, execution, security audit, or license clearance is implied."
    }
    (destination / "OPENSOURCE_HUB_PROVENANCE.json").write_text(
        json.dumps(provenance, indent=2) + "\n", encoding="utf-8"
    )
    return {"status": "downloaded", "path": str(destination), "commit": commit, "provenance": str(destination / "OPENSOURCE_HUB_PROVENANCE.json")}
