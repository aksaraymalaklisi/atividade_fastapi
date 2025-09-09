from fastapi import APIRouter, HTTPException, status, Query
from app.models import User, UserIn
from app.db import users_collection
from pymongo.errors import DuplicateKeyError
from bson import ObjectId
from typing import List, Optional

router = APIRouter()

@router.post("/users", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user_in: UserIn):
    user_dict = user_in.model_dump()
    try:
        result = await users_collection.insert_one(user_dict)
        user_dict["_id"] = str(result.inserted_id)
        return User(**user_dict)
    except DuplicateKeyError:
        raise HTTPException(status_code=409, detail="Email já cadastrado.")

@router.get("/users", response_model=List[User])
async def list_users(
    q: Optional[str] = Query(None),
    min_age: Optional[int] = Query(None, ge=0),
    max_age: Optional[int] = Query(None, ge=0),
    is_active: Optional[bool] = Query(None),
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100)
):
    query = {}
    if q:
        query["name"] = {"$regex": q, "$options": "i"}
    if min_age is not None or max_age is not None:
        query["age"] = {}
        if min_age is not None:
            query["age"]["$gte"] = min_age
        if max_age is not None:
            query["age"]["$lte"] = max_age
        if not query["age"]:
            del query["age"]
    if is_active is not None:
        query["is_active"] = is_active
    skip = (page - 1) * limit
    cursor = users_collection.find(query).sort("name", 1).skip(skip).limit(limit)
    users = []
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        users.append(User(**doc))
    return users

@router.get("/users/{id}", response_model=User)
async def get_user(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido.")
    doc = await users_collection.find_one({"_id": ObjectId(id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
    doc["_id"] = str(doc["_id"])
    return User(**doc)

@router.put("/users/{id}", response_model=User)
async def update_user(id: str, user_in: UserIn):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido.")
    user_dict = user_in.model_dump()
    try:
        result = await users_collection.update_one({"_id": ObjectId(id)}, {"$set": user_dict})
        if result.matched_count == 0:
            raise HTTPException(status_code=404, detail="Usuário não encontrado.")
        doc = await users_collection.find_one({"_id": ObjectId(id)})
        doc["_id"] = str(doc["_id"])
        return User(**doc)
    except DuplicateKeyError:
        raise HTTPException(status_code=409, detail="Email já cadastrado.")

@router.delete("/users/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID inválido.")
    result = await users_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Usuário não encontrado.")
