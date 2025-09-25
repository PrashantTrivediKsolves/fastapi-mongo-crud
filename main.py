from fastapi import FastAPI, HTTPException
from typing import List
from models import User, UpdateUser
import crud

app = FastAPI()

@app.post("/users")
def create_user(user: User):
    return crud.create_user(user.dict())

@app.get("/users")
def get_users():
    return crud.get_all_users()

@app.get("/users/{user_id}")
def get_user(user_id: str):
    user = crud.get_user_by_id(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.put("/users/{user_id}")
def update_user(user_id: str, user: UpdateUser):
    updated = crud.update_user(user_id, {k: v for k, v in user.dict().items() if v is not None})
    if not updated:
        raise HTTPException(status_code=404, detail="User not found")
    return updated

@app.delete("/users/{user_id}")
def delete_user(user_id: str):
    success = crud.delete_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
