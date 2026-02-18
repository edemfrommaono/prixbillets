from typing import Optional, List, Any
from pydantic import BaseModel
from datetime import datetime
from packages.shared_types.models import ItemCategory

class LoginRequest(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class ItemUpdate(BaseModel):
    category: Optional[ItemCategory] = None
    is_official_doc: Optional[bool] = None

class ReferenceUpdate(BaseModel):
    key: str
    value: Any

class PolicyActionCreate(BaseModel):
    country_id: int
    title: str
    description: str
    effective_date: Optional[datetime] = None
