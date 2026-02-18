from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Enum as SaEnum
from sqlalchemy.dialects.postgresql import JSONB

# --- Enums ---
class CountryStatus(str, Enum):
    RUMOR = "RUMOR"
    ANNOUNCED = "ANNOUNCED"
    CONFIRMED = "CONFIRMED"
    DENIED = "DENIED"

class ItemCategory(str, Enum):
    MENTION = "MENTION"
    ANNOUNCEMENT = "ANNOUNCEMENT"
    POLICY_ACTION = "POLICY_ACTION"
    DENIAL = "DENIAL"

class SourceType(str, Enum):
    GOVERNMENT = "GOVERNMENT"
    AVIATION_AUTHORITY = "AVIATION_AUTHORITY"
    RECOGNIZED_MEDIA = "RECOGNIZED_MEDIA"
    VERIFIED_SOCIAL = "VERIFIED_SOCIAL"
    UNVERIFIED_SOCIAL = "UNVERIFIED_SOCIAL"

# --- Models ---

class Country(SQLModel, table=True):
    __tablename__ = "countries"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    code: str = Field(index=True, unique=True) # ISO Code or similar identifier
    status: CountryStatus = Field(
        sa_column=Column(SaEnum(CountryStatus), default=CountryStatus.RUMOR, nullable=False)
    )
    flag_url: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    sources: List["Source"] = Relationship(back_populates="country")
    policy_actions: List["PolicyAction"] = Relationship(back_populates="country")
    reference_announcements: List["ReferenceAnnouncement"] = Relationship(back_populates="country")
    signals: List["Signal"] = Relationship(back_populates="country")

class Source(SQLModel, table=True):
    __tablename__ = "sources"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    url: Optional[str] = None
    source_type: SourceType = Field(sa_column=Column(SaEnum(SourceType), nullable=False))
    base_trust_score: int = Field(default=0) # 50, 40, etc.
    country_id: Optional[int] = Field(default=None, foreign_key="countries.id")
    
    # JSON structure for flexible metadata
    meta: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSONB))

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    country: Optional[Country] = Relationship(back_populates="sources")
    items: List["Item"] = Relationship(back_populates="source")

class Item(SQLModel, table=True):
    __tablename__ = "items"
    id: Optional[int] = Field(default=None, primary_key=True)
    source_id: int = Field(foreign_key="sources.id")
    category: ItemCategory = Field(sa_column=Column(SaEnum(ItemCategory), nullable=False))
    
    content: str
    url: Optional[str] = None
    published_at: datetime = Field(default_factory=datetime.utcnow)
    
    is_official_doc: bool = Field(default=False) # +20 bonus

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    source: Source = Relationship(back_populates="items")
    signals: List["Signal"] = Relationship(back_populates="item")

class Signal(SQLModel, table=True):
    __tablename__ = "signals"
    id: Optional[int] = Field(default=None, primary_key=True)
    item_id: int = Field(foreign_key="items.id")
    country_id: int = Field(foreign_key="countries.id")
    
    trust_score: int = Field(default=0) # Calculated score
    is_confirmed: bool = Field(default=False) # Score >= 70

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    item: Item = Relationship(back_populates="signals")
    country: Country = Relationship(back_populates="signals")

class PolicyAction(SQLModel, table=True):
    __tablename__ = "policy_actions"
    id: Optional[int] = Field(default=None, primary_key=True)
    country_id: int = Field(foreign_key="countries.id")
    
    title: str
    description: str
    effective_date: Optional[datetime] = None
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    country: Country = Relationship(back_populates="policy_actions")

class ReferenceAnnouncement(SQLModel, table=True):
    __tablename__ = "reference_announcements"
    id: Optional[int] = Field(default=None, primary_key=True)
    country_id: int = Field(foreign_key="countries.id")
    
    announcement_date: datetime
    description: Optional[str] = None
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    country: Country = Relationship(back_populates="reference_announcements")

class AdminUser(SQLModel, table=True):
    __tablename__ = "admin_users"
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    is_active: bool = Field(default=True)
    role: str = Field(default="admin")
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class AuditLog(SQLModel, table=True):
    __tablename__ = "audit_logs"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="admin_users.id")
    action: str
    target_table: str
    target_id: int
    changes: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSONB))
    
    created_at: datetime = Field(default_factory=datetime.utcnow)
