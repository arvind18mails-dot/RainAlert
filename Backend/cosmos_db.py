import os
from azure.cosmos import CosmosClient
from dotenv import load_dotenv

load_dotenv(
    dotenv_path=os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        ".env"
    )
)

COSMOS_ENDPOINT = os.getenv("COSMOS_ENDPOINT")
COSMOS_KEY = os.getenv("COSMOS_KEY")
COSMOS_DATABASE = os.getenv("COSMOS_DATABASE", "RainAlertDB")
COSMOS_CONTAINER = os.getenv("COSMOS_CONTAINER", "users")

if not COSMOS_ENDPOINT or not COSMOS_KEY:
    raise RuntimeError("Cosmos DB environment variables are missing.")

client = CosmosClient(COSMOS_ENDPOINT, credential=COSMOS_KEY)

database = client.get_database_client(COSMOS_DATABASE)
users_container = database.get_container_client(COSMOS_CONTAINER)


def get_all_users():
    """Fetch all registered users from Cosmos DB."""
    return list(
        users_container.query_items(
            query="SELECT * FROM c",
            enable_cross_partition_query=True
        )
    )


def save_user(user):
    """Insert or update a user using email as the partition key."""
    user["id"] = user["email"].strip().lower()

    return users_container.upsert_item(body=user)