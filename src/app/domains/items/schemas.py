from typing import Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator

# Shared properties
class ItemBase(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = None

# Properties to receive on item creation
class ItemCreate(ItemBase):
    title: str
    price: int

    @field_validator('title')
    @classmethod
    def title_must_be_capitalized(cls, v: str) -> str:
        if not v[0].isupper():
            raise ValueError('Title must start with a capital letter')
        return v

    @field_validator('price')
    @classmethod
    def price_must_be_positive(cls, v: int) -> int:
        if v <= 0:
            raise ValueError('Price must be greater than zero')
        return v

# Properties to receive on item update
class ItemUpdate(ItemBase):
    pass

class ItemInDBBase(ItemBase):
    id: int
    title: str
    owner_id: int
    model_config = ConfigDict(from_attributes=True)

# Properties to return to client
class Item(ItemInDBBase):
    pass

class ItemInDB(ItemInDBBase):
    pass
