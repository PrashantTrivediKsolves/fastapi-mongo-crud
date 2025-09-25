from bson import ObjectId
from database import user_collection

def serialize_user(user) -> dict:
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "age": user["age"]
    }

def create_user(user: dict):
    new_user = user_collection.insert_one(user)
    created_user = user_collection.find_one({"_id": new_user.inserted_id})
    return serialize_user(created_user)

def get_all_users():
    users = user_collection.find()
    return [serialize_user(user) for user in users]

def get_user_by_id(user_id: str):
    user = user_collection.find_one({"_id": ObjectId(user_id)})
    return serialize_user(user) if user else None

def update_user(user_id: str, data: dict):
    user_collection.update_one({"_id": ObjectId(user_id)}, {"$set": data})
    updated_user = user_collection.find_one({"_id": ObjectId(user_id)})
    return serialize_user(updated_user) if updated_user else None

def delete_user(user_id: str):
    result = user_collection.delete_one({"_id": ObjectId(user_id)})
    return result.deleted_count > 0
