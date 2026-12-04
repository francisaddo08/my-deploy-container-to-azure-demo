from constants import RG, CONTAINER_IMAGE
from azquery import az_query
from runquiet import run_quiet

def create_acr_and_build_image(acr_name: str) -> bool:
    print(f"Creating azure container Registry '{acr_name},,,")
    existing = az_query(
        ["az", "acr", "show", "--resource-group", RG, "--name",acr_name,
          "--query", "name", "-o", "tsv"
         ])
    if not existing:
        if not  run_quiet(
            "Create Azure Container Registry",
            ["az", "acr", "create",
             "--resource-group", RG,
             "--name", acr_name,
             "--sku", "Basic",
             "--admin-enabled", "false"
             ]
        ):
            return False
        print(f"ACR created: {acr_name}")
    else:
        print(f"ACR already exist: {acr_name}")
    print(f"Login server: {acr_name}.azurecr.io")

    print()
    print("Builing and pushing container image to ACR...")
    print("This may take a few munites")

    if not run_quiet(
        "Build and push container image",
         [
             "az", "acr", "build",
             "--resource-group", RG,
             "--image", CONTAINER_IMAGE,
             "--file", "api/Dockerfile",
             "--no-logs",
             "api/",
         ]
                     ):
        return False
    print(f"Image built and pushed: {acr_name}.azurecr.io/{CONTAINER_IMAGE}")
    return True

    
