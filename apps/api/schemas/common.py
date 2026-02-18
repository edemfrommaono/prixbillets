from typing import Generic, TypeVar, Optional, Any
from pydantic import BaseModel

T = TypeVar("T")

class MetaData(BaseModel):
    page: Optional[int] = None
    limit: Optional[int] = None
    total: Optional[int] = None
    has_next: Optional[bool] = None

class StandardResponse(BaseModel, Generic[T]):
    data: Optional[T] = None
    meta: Optional[MetaData] = None
    error: Optional[Any] = None

class ErrorDetails(BaseModel):
    code: str
    message: str
    details: Optional[Any] = None

class ErrorResponse(BaseModel):
    error: ErrorDetails
