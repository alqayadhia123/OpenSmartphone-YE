"""Read-only host capability probe."""
import platform
import shutil
import sys

TOOLS = ("mmcli", "nmcli", "qmicli", "mbimcli", "lsusb", "adb", "fastboot", "kicad-cli", "FreeCAD")

def report():
    return {
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "tools": {name: shutil.which(name) for name in TOOLS},
    }
