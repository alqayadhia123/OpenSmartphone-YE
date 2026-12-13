"""Optional read-only ModemManager discovery using mmcli -L only."""
import shutil
import subprocess

def list_modems(timeout: int = 10) -> dict:
    executable = shutil.which("mmcli")
    if not executable:
        return {"status": "blocked", "reason": "mmcli is not installed", "modems": None}
    try:
        result = subprocess.run([executable, "-L"], capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        return {"status": "error", "reason": "mmcli timed out", "modems": None}
    if result.returncode != 0:
        return {"status": "error", "reason": result.stderr.strip() or f"mmcli exited {result.returncode}", "modems": None}
    return {"status": "ok", "reason": None, "modems": result.stdout.strip()}
