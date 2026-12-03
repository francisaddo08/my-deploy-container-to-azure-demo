import sys
import os
from pathlib import Path



def _preflight() -> None:
    """ this function anchor cwd to the script folder so az acr build"""
    print("From preflight module")
    script_dir = Path(__file__).resolve().parent
    dockerfile = script_dir/"api"/"Dockerfile"
    if not dockerfile.is_file():
        print("Error: api/Dockerfile dont exist in the right folder")
        sys.exit(1)
    os.chdir(script_dir)
