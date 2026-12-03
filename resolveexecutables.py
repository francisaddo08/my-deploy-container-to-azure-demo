import shutil
import sys


_EXE_CACHE: dict[str,str] = {}


def _resolve_exe(name: str) -> str:
    """Locate an executable on Path handle az.cmd on windows"""
    cached = _EXE_CACHE.get(name)
    if cached:
        return cached
    resolved = shutil.which(name)
    if not resolved:
        print(f"Error: No Executable file with name: {name} was found on the Path")
        sys.exit(1)
    _EXE_CACHE[name] = resolved
    print(f"Resolved Executable is: {resolved}")
    return resolved


if __name__=="__main__":
    _resolve_exe("az")
