import sys
from azquery import az_query
def require_az_login()  ->  str:
    """ Return the signed-in object id or exist if not logged in"""
    user_object_id = az_query(
        ["az","ad","signed-in-user", "show", "--query","id","-o","tsv"]
    )
    if not user_object_id:
        print("Error: Not Authenticated with Azure, please run: az login")
        sys.exit(1)
    return user_object_id


if __name__=="__main__":
  result =  require_az_login()
  print(result)
