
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


def main() -> None:
    print("from main function")
    _preflight()
    user_object_id=require_az_login()
    acr_name, app_plan,app_name = _derived_names(user_object_id)

    while True:
        show_menu(acr_name, app_plan)

 


if __name__ == "__main__":
    main()

