from typing import List, Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domains.items.models import Item
from app.domains.items.schemas import ItemCreate, ItemUpdate

class ItemRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get(self, id: int) -> Optional[Item]:
        query = select(Item).where(Item.id == id)
        result = await self.session.execute(query)
        return result.scalar_one_or_none()

    async def get_multi_by_owner(
        self, *, owner_id: int, skip: int = 0, limit: int = 100
    ) -> List[Item]:
        query = select(Item).where(Item.owner_id == owner_id).offset(skip).limit(limit)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def create_with_owner(
        self, *, obj_in: ItemCreate, owner_id: int
    ) -> Item:
        db_obj = Item(
            title=obj_in.title,
            description=obj_in.description,
            price=obj_in.price,
            owner_id=owner_id,
        )
        self.session.add(db_obj)
        await self.session.commit()
        await self.session.refresh(db_obj)
        return db_obj

    async def update(self, *, db_obj: Item, obj_in: ItemUpdate) -> Item:
        update_data = obj_in.model_dump(exclude_unset=True)
        for field in update_data:
            setattr(db_obj, field, update_data[field])
        self.session.add(db_obj)
        await self.session.commit()
        await self.session.refresh(db_obj)
        return db_obj

    async def remove(self, *, id: int) -> Item:
        query = select(Item).where(Item.id == id)
        result = await self.session.execute(query)
        obj = result.scalar_one()
        await self.session.delete(obj)
        await self.session.commit()
        return obj
