from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.domains.items import schemas
from app.domains.items.service import ItemService
from app.domains.items.tasks import process_item_task

router = APIRouter()

@router.get("/", response_model=List[schemas.Item])
async def read_items(
    session: deps.SessionDep,
    current_user: deps.TokenDep,
    skip: int = 0,
    limit: int = 100,
) -> Any:
    """
    Retrieve items.
    """
    # Resolve user from token
    # Note: In a real app, deps.get_current_user would return the User object directly
    # Here we simulate fetching the user to pass to the service
    from app.domains.users.service import UserService
    user_service = UserService(session)
    user = await user_service.get(int(current_user.sub))
    if not user:
         raise HTTPException(status_code=404, detail="User not found")

    service = ItemService(session)
    return await service.get_my_items(user=user, skip=skip, limit=limit)

@router.post("/", response_model=schemas.Item)
async def create_item(
    *,
    session: deps.SessionDep,
    current_user: deps.TokenDep,
    item_in: schemas.ItemCreate,
) -> Any:
    """
    Create new item.
    """
    from app.domains.users.service import UserService
    user_service = UserService(session)
    user = await user_service.get(int(current_user.sub))
    if not user:
         raise HTTPException(status_code=404, detail="User not found")

    service = ItemService(session)
    return await service.create_item(user=user, item_in=item_in)

@router.put("/{id}", response_model=schemas.Item)
async def update_item(
    *,
    session: deps.SessionDep,
    current_user: deps.TokenDep,
    id: int,
    item_in: schemas.ItemUpdate,
) -> Any:
    """
    Update an item.
    """
    from app.domains.users.service import UserService
    user_service = UserService(session)
    user = await user_service.get(int(current_user.sub))
    if not user:
         raise HTTPException(status_code=404, detail="User not found")

    service = ItemService(session)
    return await service.update_item(user=user, item_id=id, item_in=item_in)

@router.delete("/{id}", response_model=schemas.Item)
async def delete_item(
    *,
    session: deps.SessionDep,
    current_user: deps.TokenDep,
    id: int,
) -> Any:
    """
    Delete an item.
    """
    from app.domains.users.service import UserService
    user_service = UserService(session)
    user = await user_service.get(int(current_user.sub))
    if not user:
         raise HTTPException(status_code=404, detail="User not found")

    service = ItemService(session)
    return await service.delete_item(user=user, item_id=id)

@router.post("/{id}/process", response_model=schemas.Item, status_code=202)
async def process_item(
    *,
    session: deps.SessionDep,
    current_user: deps.TokenDep,
    id: int,
) -> Any:
    """
    Trigger a background task for an item.
    
    This endpoint initiates a long-running background process (e.g., analysis, report generation)
    for the specified item. The task is offloaded to a Celery worker and does not block the API.
    
    - **id**: The ID of the item to process.
    - **Returns**: The item object. The task runs asynchronously.
    """
    from app.domains.users.service import UserService
    user_service = UserService(session)
    user = await user_service.get(int(current_user.sub))
    if not user:
         raise HTTPException(status_code=404, detail="User not found")

    service = ItemService(session)
    item = await service.repository.get(id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    # Trigger background task
    process_item_task.delay(item_id=item.id, action="analyze")
    
    return item
