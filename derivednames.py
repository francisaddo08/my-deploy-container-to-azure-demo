import hashlib
def _derived_names(user_object_id: str) -> tuple[str,str,str]:
    user_hash = hashlib.sha1(user_object_id.encode("utf-8")).hexdigest()[:8]
    return (
        f"acr{user_hash}",
        f"plan-docprocessor-{user_hash}",
         f"app-docprocessor-{user_hash}"

    )

if __name__ == "__main__":
    result =_derived_names("8363fb69-35a3-4408-afe2-69a7c20d5251")
    for name in result:
        print(name)
