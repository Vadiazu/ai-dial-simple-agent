import json
import time
from task.tools.users.user_client import UserClient
from task.tools.users.models.user_info import UserCreate, UserUpdate

uc = UserClient()

print("\nStarting scripted user flow against http://localhost:8041")

# 1. Create a new user
new_user = {
    "name": "Test",
    "surname": "User",
    "email": f"test.user.{int(time.time())}@example.com",
    "about_me": "Created by automated test",
}
print("\n1) Creating user:")
print(json.dumps(new_user, indent=2))
try:
    created = uc.add_user(UserCreate.model_validate(new_user))
    print("Create response:", created)
except Exception as e:
    print("Create failed:", e)
    raise

# Try to parse created user id from response text
created_id = None
try:
    # many implementations return the created object JSON in response.text
    created_json = json.loads(created)
    if isinstance(created_json, dict) and "id" in created_json:
        created_id = int(created_json["id"])
except Exception:
    # fallback: search by email
    pass

if not created_id:
    print("Could not parse id from create response; searching by email...")
    try:
        results = uc.search_users(email=new_user["email"])
        print("Search result:\n", results)
        # naive parse: find first numeric id in the result block
        import re
        m = re.search(r"id:\s*(\d+)", results)
        if m:
            created_id = int(m.group(1))
    except Exception as e:
        print("Search failed:", e)

if not created_id:
    print("ERROR: could not locate created user id; aborting")
else:
    print(f"\n2) Retrieved created user id: {created_id}")
    # 3. Get user by id
    try:
        detail = uc.get_user(created_id)
        print("\nGet user response:\n", detail)
    except Exception as e:
        print("Get user failed:", e)

    # 4. Update user
    try:
        update_payload = {"name": "UpdatedName"}
        up = UserUpdate.model_validate(update_payload)
        result = uc.update_user(created_id, up)
        print("\nUpdate response:\n", result)
    except Exception as e:
        print("Update failed:", e)

    # 5. Delete user
    try:
        res = uc.delete_user(created_id)
        print("\nDelete response:\n", res)
    except Exception as e:
        print("Delete failed:", e)

print("\nScript finished")
