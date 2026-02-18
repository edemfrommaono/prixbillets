from typing import List, Optional
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select, desc
from apps.api.database import get_session
from packages.shared_types.models import Country, Item, Source, CountryStatus, ReferenceAnnouncement, Signal, PolicyAction
from apps.api.schemas.public import CountryResponse, ItemResponse, SourceResponse
from sqlalchemy.orm import selectinload

router = APIRouter(prefix="/public", tags=["public"])

@router.get("/reference")
def get_reference():
    return {
        "statuses": [s.value for s in CountryStatus],
        # Add other reference data as needed
    }

@router.get("/countries", response_model=List[CountryResponse])
def get_countries(
    status: Optional[CountryStatus] = None,
    min_score: Optional[int] = Query(None, ge=0, le=100),
    session: Session = Depends(get_session)
):
    statement = select(Country)
    if status:
        statement = statement.where(Country.status == status)
    
    # Filtering by score would require a join with signals or a pre-calculated score field
    # For now, we'll return all and let the frontend filter if needed, or implement complex query later
    
    countries = session.exec(statement).all()
    return countries

@router.get("/country/{code}", response_model=CountryResponse)
def get_country(code: str, session: Session = Depends(get_session)):
    statement = select(Country).where(Country.code == code)
    country = session.exec(statement).first()
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")
    return country

@router.get("/feed", response_model=List[ItemResponse])
def get_feed(
    page: int = 1,
    limit: int = 10,
    search: Optional[str] = None,
    session: Session = Depends(get_session)
):
    offset = (page - 1) * limit
    statement = select(Item).options(selectinload(Item.source)).order_by(desc(Item.published_at)).offset(offset).limit(limit)
    
    if search:
        # Simple wildcard search, can be replaced by Meilisearch later
        statement = statement.where(Item.content.ilike(f"%{search}%"))
        
    items = session.exec(statement).all()
    return items

@router.get("/updates")
def get_updates(session: Session = Depends(get_session)):
    # Placeholder for recent updates logic
    return []
