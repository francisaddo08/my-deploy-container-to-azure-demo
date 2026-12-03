rg = "deploy-container-demo-rg"
location = "uksouth"

from clearscreen import clear_screen
def show_menu(acr_name:str, app_plan:str) -> None:
    clear_screen()
    print("=====================================================================")
    print("    App Service Container Exercise - Deployment Script")
    print("=====================================================================")
    print(f"Resource Group: {rg}")
    print(f"Location: {location}")
    print(f"ACR Name: {acr_name}")
    print(f"App Service Plan: {app_plan}")
    print("=====================================================================")
    print("1. Create Azure Container Registry and build container image")
    print("2. Create App Service Plan")
    print("3. Check deployment status")
    print("4. Exit")
    print("=====================================================================")
show_menu("","")

   