import json
import os

from cosmos_db import get_all_users, save_user

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, "users.json")


def migrate_users():
    if not os.path.exists(USERS_FILE):
        print("users.json file not found.")
        return

    with open(USERS_FILE, "r", encoding="utf-8") as file:
        users = json.load(file)

    if not isinstance(users, list):
        print("Invalid users.json format.")
        return

    existing_users = get_all_users()

    if existing_users:
        print("Cosmos DB already contains users.")
        print("Migration stopped to prevent overwriting existing data.")
        return

    migrated = 0
    skipped = 0

    for user in users:
        if not isinstance(user, dict) or not user.get("email"):
            skipped += 1
            continue

        save_user(user.copy())
        migrated += 1

    print("\nMigration completed!")
    print("Users migrated:", migrated)
    print("Users skipped:", skipped)

    print("Cosmos DB total users:", len(get_all_users()))


if __name__ == "__main__":
    migrate_users()