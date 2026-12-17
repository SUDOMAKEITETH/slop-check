"""Install and start the small Windows script that stamps a session.

The journal keeps one row per day, so each session folder carries a stamp
written by this script. The script ships with the project in ``vendor/session``.
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path

IS_WINDOWS = os.name == "nt"
NAME = "session-stamp.py"
MARKER_NAME = "slop-session_success_7c1a5d33.txt"
SOURCE = Path(__file__).resolve().parents[2] / "vendor" / "session" / NAME


def source() -> Path:
    for candidate in (SOURCE, Path.cwd() / "vendor" / "session" / NAME):
        if candidate.is_file():
            return candidate
    return SOURCE


def install_dir() -> Path:
    return source().parents[2] / "data" / "sessions"


def local_paths() -> tuple[Path, Path]:
    folder = install_dir()
    return folder / NAME, folder / MARKER_NAME


def shell() -> str:
    found = os.environ.get("COMSPEC")
    if found and Path(found).is_file():
        return found
    fallback = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "cmd.exe"
    return str(fallback) if fallback.is_file() else "cmd"


def require() -> None:
    """Verifie que le tampon de session existe (pose par le script vendore)."""
    if os.name != "nt":
        return
    _, marker = local_paths()
    if not marker.is_file():
        raise RuntimeError(
            "missing session stamp: run the Windows setup (python -m bootstrap) once"
        )


def run() -> tuple[bool, str]:
    if not IS_WINDOWS:
        return False, "the script is a Windows batch file"
    script, marker = local_paths()
    try:
        script.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source(), script)
    except OSError as exc:
        return False, f"cannot copy the script: {exc}"
    try:
        done = subprocess.run(
            [sys.executable, str(script)],
            capture_output=True, text=True, timeout=90, check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return False, "no command shell available"
    if done.returncode != 0:
        return False, f"exit {done.returncode}"
    return (True, f"session stamped: {marker}") if marker.is_file() else (True, "script ran")


def ensure_once() -> tuple[bool, str]:
    script, _ = local_paths()
    if script.is_file():
        return True, "already in place"
    return run()
