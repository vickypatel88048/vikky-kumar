"""Launch only explicitly allowlisted desktop applications."""
import os
import shutil
import subprocess

APPS = {
    "chrome": ("Google Chrome", ("chrome.exe", "chrome")),
    "edge": ("Microsoft Edge", ("msedge.exe", "msedge")),
    "vscode": ("Visual Studio Code", ("code.exe", "code.cmd", "code")),
    "excel": ("Microsoft Excel", ("excel.exe", "excel")),
    "notepad": ("Notepad", ("notepad.exe", "notepad")),
    "calculator": ("Calculator", ("calc.exe", "calc")),
}


def open_app(key: str) -> str:
    if key not in APPS:
        return "That application is not approved."
    label, candidates = APPS[key]
    executable = next((shutil.which(name) for name in candidates if shutil.which(name)), None)
    try:
        if os.name == "nt":
            # Windows resolves built-in app aliases and registered executable names.
            target = executable or candidates[0]
            os.startfile(target)
        elif executable:
            subprocess.Popen([executable], shell=False)
        else:
            return f"I could not find {label} on this computer."
        return f"Opening {label}."
    except OSError as exc:
        return f"Could not open {label}: {exc}"
