"""Read-only ModemManager adapter; never changes modem or SIM state."""
import json, re, shutil, subprocess
from collections.abc import Mapping

def _run(args, timeout):
    executable = shutil.which("mmcli")
    if not executable: raise FileNotFoundError("mmcli is not installed")
    return subprocess.run([executable, *args], capture_output=True, text=True, timeout=timeout, check=False)

def list_modems(timeout=10):
    try: result = _run(["-L"], timeout)
    except FileNotFoundError as exc: return {"status":"blocked","reason":str(exc),"modems":None}
    except subprocess.TimeoutExpired: return {"status":"error","reason":"mmcli timed out","modems":None}
    if result.returncode: return {"status":"error","reason":result.stderr.strip() or f"mmcli exited {result.returncode}","modems":None}
    return {"status":"ok","reason":None,"modems":result.stdout.strip()}

def _flatten(value, prefix=""):
    result = {}
    if isinstance(value, Mapping):
        for key, child in value.items():
            path = f"{prefix}.{key}" if prefix else str(key)
            result.update(_flatten(child, path))
    else: result[prefix.lower()] = value
    return result

def _pick(flat, suffixes):
    for key, value in flat.items():
        if any(key.endswith(suffix) for suffix in suffixes): return value
    return None

def _signal_percent(value):
    if isinstance(value, Mapping): value = value.get("value", value.get("quality"))
    if isinstance(value, str):
        match = re.search(r"(-?\d+(?:\.\d+)?)", value)
        value = match.group(1) if match else None
    try: number = float(value)
    except (TypeError, ValueError): return None
    return round(number) if 0 <= number <= 100 else None

def inspect_modem(index, timeout=10):
    """Return a privacy-minimized, read-only snapshot for a numeric index."""
    index = str(index)
    if not index.isdecimal(): raise ValueError("modem index must be a non-negative integer")
    try: result = _run(["-m", index, "-J"], timeout)
    except FileNotFoundError as exc: return {"status":"blocked","reason":str(exc),"modem_index":index}
    except subprocess.TimeoutExpired: return {"status":"error","reason":"mmcli timed out","modem_index":index}
    if result.returncode: return {"status":"error","reason":result.stderr.strip() or f"mmcli exited {result.returncode}","modem_index":index}
    try: payload = json.loads(result.stdout)
    except json.JSONDecodeError: return {"status":"error","reason":"mmcli returned invalid JSON","modem_index":index}
    flat = _flatten(payload)
    state = _pick(flat, ("modem.generic.state","generic.state"))
    registration = _pick(flat, ("modem.generic.registration-state","generic.registration-state"))
    operator = _pick(flat, ("modem.generic.operator-name","generic.operator-name"))
    access = _pick(flat, ("modem.generic.access-technologies","generic.access-technologies"))
    signal = _pick(flat, ("modem.generic.signal-quality.value","generic.signal-quality.value","modem.generic.signal-quality","generic.signal-quality"))
    if isinstance(signal, Mapping): signal = signal.get("value", signal.get("quality"))
    return {"status":"ok","evidence_level":"BENCH_PARTIAL","modem_index":index,"state":state,"registration":registration,"operator":operator,"access_technologies":access,"signal_quality_percent":_signal_percent(signal),"privacy":"IMEI/IMSI/ICCID/MSISDN and raw modem JSON are not returned","note":"Read-only snapshot; not proof of data, voice, SMS or RF compliance."}
