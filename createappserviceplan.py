from azquery import az_query
from runquiet import run_quiet
from constants import RG, LOCATION
from writeenvironmentfiles import write_env_files

def create_app_service_plan(acr_name: str, app_plan: str, app_name: str) -> bool:
    print(f"Creating App Service Plan {app_plan}...")
    existing = az_query(
        ["az", "appservice",  "plan" , "show", "--resource-group", RG , 
            "--name", app_plan, "--query", "name", "-o", "tsv"  
              ]
    )
    if not  existing:
        if not run_quiet(
            "Create AppService Plan",
            ["az", "appservice", "plan", "create",
             "--resource-group", RG,
             "--name", app_plan,
             "location", LOCATION,
             "sku", "P0v3",
             "--is-linux",
             ]
            ):
            return False
        print(f"App Service Plan creatd: {app_plan}")
        print(" SKU: P0v3 (Premium v3 tier)")
    else:
        print(f"App Service Plan already exists: {app_plan}")

    write_env_files({
        "RESOURCE_GROUP":RG,
        "ACR_NAME": acr_name,
        "APP_PLAN": app_plan,
        "APP_NAME":app_name,
        "LOCATION": LOCATION
    })
    print()
    print("Environment variables saved to: .env and .env.ps1")
    
    return True