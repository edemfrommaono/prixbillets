from typing import List, Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from apps.api.database import get_session
from apps.api.routers.auth import get_current_active_user
from packages.shared_types.models import Item, PolicyAction, AdminUser, ItemCategory
from apps.api.schemas.admin import ItemUpdate, PolicyActionCreate, ReferenceUpdate
from apps.api.schemas.public import ItemResponse

router = APIRouter(prefix="/admin", tags=["admin"])

@router.post("/items/{item_id}/validate", response_model=ItemResponse)
def validate_item(
    item_id: int,
    item_update: ItemUpdate,
    session: Session = Depends(get_session),
    current_user: AdminUser = Depends(get_current_active_user)
):
    item = session.get(Item, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    if item_update.category:
        item.category = item_update.category
    if item_update.is_official_doc is not None:
        item.is_official_doc = item_update.is_official_doc
        
    session.add(item)
    session.commit()
    session.refresh(item)
    return item

@router.post("/reference/set")
def set_reference(
    reference_update: ReferenceUpdate,
    session: Session = Depends(get_session),
    current_user: AdminUser = Depends(get_current_active_user)
):
    # This is a placeholder for a more complex reference data management system.
    # In a real app, this might update a 'ReferenceData' table or similar.
    return {"message": "Reference updated", "key": reference_update.key, "value": reference_update.value}

@router.post("/policy-actions", response_model=PolicyAction)
def create_policy_action(
    policy_action: PolicyActionCreate,
    session: Session = Depends(get_session),
    current_user: AdminUser = Depends(get_current_active_user)
):
    new_policy_action = PolicyAction(**policy_action.dict())
    session.add(new_policy_action)
    session.commit()
    session.refresh(new_policy_action)
    return new_policy_action

@router.get("/items/pending", response_model=List[ItemResponse])
def get_pending_items(
    session: Session = Depends(get_session),
    current_user: AdminUser = Depends(get_current_active_user)
):
    # Example logic: items that are mentions but haven't been validated/categorized further
    statement = select(Item).where(Item.category == ItemCategory.MENTION)
    items = session.exec(statement).all()
    return items
