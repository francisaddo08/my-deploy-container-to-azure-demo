from constants import RG , LOCATION
from azquery import az_query
from runquiet import run_quiet

def create_resource_group() -> bool:
    print("Checking/creating resource group '{RG}',,,")
    exists = az_query(["az","group","exists", "--name", RG])
    if exists == "false":
        if not run_quiet(
            "Create resource group",
            [
                "az", "group", "create",
                "--name",RG

            ]
            ):
            return False
    else:
        print(f"Resource group already exists: {RG}")
