from pymongo import MongoClient

MONGO_URL = "mongodb://localhost:27017"  # default local connection
client = MongoClient(MONGO_URL)

# choose database
db = client["fastapi_mongo_db"]

# choose collection
user_collection = db["users"]
