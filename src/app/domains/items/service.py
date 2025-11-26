from typing import List, Optional
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.domains.items.models import Item
from app.domains.items.repository import ItemRepository
from app.domains.items.schemas import ItemCreate, ItemUpdate
from app.domains.users.models import User

class ItemService:
    def __init__(self, session: AsyncSession):
        self.repository = ItemRepository(session)

    async def get_my_items(
        self, user: User, skip: int = 0, limit: int = 100
    ) -> List[Item]:
        return await self.repository.get_multi_by_owner(
            owner_id=user.id, skip=skip, limit=limit
        )

    async def create_item(self, user: User, item_in: ItemCreate) -> Item:
        return await self.repository.create_with_owner(
            obj_in=item_in, owner_id=user.id
        )

    async def update_item(
        self, user: User, item_id: int, item_in: ItemUpdate
    ) -> Item:
        item = await self.repository.get(item_id)
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Item not found"
            )
        if item.owner_id != user.id and not user.is_superuser:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Not enough permissions"
            )
        return await self.repository.update(db_obj=item, obj_in=item_in)

    async def delete_item(self, user: User, item_id: int) -> Item:
        item = await self.repository.get(item_id)
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Item not found"
            )
        if item.owner_id != user.id and not user.is_superuser:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Not enough permissions"
            )
        return await self.repository.remove(id=item_id)
