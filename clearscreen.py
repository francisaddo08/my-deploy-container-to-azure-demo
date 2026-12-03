import subprocess
import sys
import os

def clear_screen() -> None:
    """Clear the terminal across bash, zsh, PowerShell, cmd and Git Bash"""
    cmd = "cls" if os.name == "nt" else "clear"
    result = subprocess.run([cmd], shell=True)
    if result.returncode !=0:
        sys.stdout.write("\x1b[2J\x1b[3J\x1b[H")
        sys.stdout.flush()

