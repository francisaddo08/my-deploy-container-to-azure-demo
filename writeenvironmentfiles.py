from pathlib import Path

def write_env_files(env_vars: dict[str, str], directory: str = ".") -> None:
    """Write .env (bash) and .env.ps1 (PowerShell) side by side
        
         Write UTF-8 without BOM and LF line ending so both bash 'source' 
         and PowerShell dot-source read them correctly on every supported shell
    
    """
    target_dir = Path(directory)
    target_dir.mkdir(parents=True, exist_ok=True)

    def bash_escape(value:str) -> str:
        return (
            value.replace("\\", "\\\\")
            .replace("", '\\"')
            .replace("$","\\$")
            .replace("`", "\\`")
          )
    def ps_scapes(value : str) -> str:
        return (
            value.replace("`","``")
            .replace("",'`"')
            .replace("$", "`$")
        )
    
    bash_lines = [f'export {k}="{bash_escape(v)}"\n' for k, v in env_vars.items()]
    ps_lines =[f'$env:{k} = "{ps_scapes(v)}"\n' for k,v in env_vars.items()]
    
    with open(target_dir / ".env", "w", encoding="utf-8", newline="\n") as f:
        f.writelines(bash_lines)
    with open(target_dir / ".env.ps1","w",encoding="utf-8", newline="\n") as f:
        f.writelines(ps_lines)