from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# Base Post layout
class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


# Used when incoming payload is validating during a create action
class PostCreate(PostBase):
    pass


# Standard API Out schema for Posts
class PostResponse(PostBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # Pydantic v2 compatible (formerly orm_mode = True)


# Optional fields during resource updates
class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None


# User inputs
class UserCreate(BaseModel):
    email: EmailStr
    password: str


# Pure outgoing profile validation data (hides hashed password)
class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email : EmailStr
    password : str

class Token(BaseModel):
    access_token : str
    token_type : str

class TokenData(BaseModel):
    id : Optional[int] = None