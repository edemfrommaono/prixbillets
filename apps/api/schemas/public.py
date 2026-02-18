from typing import List, Optional, Any
from pydantic import BaseModel
from datetime import datetime
from packages.shared_types.models import CountryStatus, ItemCategory, SourceType

class SourceResponse(BaseModel):
    id: int
    name: str
    url: Optional[str]
    source_type: SourceType
    base_trust_score: int

class ItemResponse(BaseModel):
    id: int
    category: ItemCategory
    content: str
    url: Optional[str]
    published_at: datetime
    is_official_doc: bool
    source: SourceResponse

class CountryResponse(BaseModel):
    id: int
    name: str
    code: str
    status: CountryStatus
    flag_url: Optional[str]
    # simplified for list view, detailed view might include more
