from typing import Any, Generic, List, TypeVar
from pydantic import BaseModel, ConfigDict

ModelType = TypeVar("ModelType", bound=BaseModel)

class ResponseBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class Page(ResponseBase, Generic[ModelType]):
    items: List[ModelType]
    total: int
    page: int
    size: int
    pages: int

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: str | None = None
