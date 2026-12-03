import subprocess
from resolveexecutables import _resolve_exe


def az_query(az_cli_name_and_parameters: list[str]) -> str:
    """Run az cli .. -o tsv returns stripped stdout or empty"""
    argv = [  _resolve_exe(az_cli_name_and_parameters[0]),  *az_cli_name_and_parameters[1:]]
    result = subprocess.run(argv, capture_output=True, text=True, check=False)
    if result.returncode !=0:
       return ""
    return (result.stdout or "").strip()
    


 
    


if __name__ =="__main__":
 az_query( ["az", "ad", "signed-in-user", "show", "--query", "id", "-o", "tsv"])
  
