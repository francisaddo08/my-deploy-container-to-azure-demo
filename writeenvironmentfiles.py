from pathlib import Path

def write_env_files(env_vars: dict[str, str], directory: str = ".") -> None:
    """Write .env (bash) and .env.ps1 (PowerShell) side by side
        
         Write UTF-8 without BOM and LF line ending so both bash 'source' 
         and PowerShell dot-source read them correctly on every supported shell
    
    """
    target_dir = Path(directory)
    target_dir.mkdir(parents=True, exist_ok=True)

