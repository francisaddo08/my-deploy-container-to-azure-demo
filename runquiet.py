from resolveexecutables import _resolve_exe
import subprocess

def run_quiet(description: str, argv: list[str]) -> bool:
    """Run a command, print an error on failure, return success as bool"""
    argv = [_resolve_exe(argv[0], *argv[1:]  )]
    result = subprocess.run(argv, capture_output=True, text=True, check=False)
    if result.returncode !=0:
        print(f"Error: {description} failed (exit code {result.returncode})")
        conbined = (result.stdout or "") + (result.stderr or "")
        if conbined.strip():
            print(conbined.strip())
        return False
    return True    
