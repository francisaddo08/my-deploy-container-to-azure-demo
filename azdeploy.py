
#====================================================================================
# Azure Resources
#====================================================================================
    


#=====================================================================================
# imports
#======================================================================================
from preflight import _preflight
from azlogin import require_az_login
from derivednames import _derived_names
from showmenu import show_menu
from clearscreen import clear_screen
from createresourcegroup import create_resource_group
from createacrandbuildimage import create_acr_and_build_image
from pause import pause


def main() -> None:
    print("from main function")
    _preflight()
    user_object_id=require_az_login()
    acr_name, app_plan,app_name = _derived_names(user_object_id)

    while True:
        show_menu(acr_name, app_plan)
        choice = input("Please select an option (1-4): ").strip()

        if choice in {"1","2","3","4"}:
            clear_screen()

        if choice == "1":
             print()
             if create_resource_group():
                  print()
                  create_acr_and_build_image(acr_name)
             print()
             pause()
        elif choice == "2":
             print()
             if create_resource_group():
                  print()
                  create_app_service_plan(acr_name,app_plan, app_name)


if __name__ == "__main__":
        main()

