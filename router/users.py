from fastapi import APIRouter, HTTPException
from models.user import User
from schemas.user import UserCreate, UserResponse
from auth import get_password_hash

user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.post("/register", response_model=UserResponse, status_code=201)
async def register_user(user_data: UserCreate):
    """Register a new user"""
    # Check if user already exists
    existing_user = await User.find_one(User.email == user_data.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Create new user with hashed password
    hashed_password = get_password_hash(user_data.password)
    user_dict = user_data.model_dump()
    user_dict.pop("password")
    user_dict["hashed_password"] = hashed_password

    user = User(**user_dict)
    await user.save()
    return user
