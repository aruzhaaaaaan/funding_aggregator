from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserRead(BaseModel):
    id: int
    email: EmailStr
    is_active: bool
    is_admin: bool
    created_at: Optional[datetime]

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class GrantCreate(BaseModel):
    title: str
    description: Optional[str] = None
    organization: Optional[str] = None
    amount_min: Optional[int] = None
    amount_max: Optional[int] = None
    currency: Optional[str] = None
    deadline: Optional[datetime] = None
    url: Optional[str] = None
    tags: Optional[str] = None


class GrantRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    organization: Optional[str]
    amount_min: Optional[int]
    amount_max: Optional[int]
    currency: Optional[str]
    deadline: Optional[datetime]
    url: Optional[str]
    tags: Optional[str]
    created_at: Optional[datetime]

    class Config:
        orm_mode = True


class GrantUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    organization: Optional[str]
    amount_min: Optional[int]
    amount_max: Optional[int]
    currency: Optional[str]
    deadline: Optional[datetime]
    url: Optional[str]
    tags: Optional[str]
