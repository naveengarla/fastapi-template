from typing import Any, Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.core import security
from app.domains.users import schemas
from app.domains.users.service import UserService
from app.schemas.base import Token

router = APIRouter()

@router.post("/login/access-token", response_model=Token)
async def login_access_token(
    session: deps.SessionDep, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    service = UserService(session)
    user = await service.authenticate(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    elif not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    
    access_token = security.create_access_token(subject=user.id)
    return {
        "access_token": access_token,
        "token_type": "bearer",
    }

@router.post("/", response_model=schemas.User)
async def create_user(
    *,
    session: deps.SessionDep,
    user_in: schemas.UserCreate,
) -> Any:
    """
    Create new user.
    """
    service = UserService(session)
    user = await service.get_by_email(user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this username already exists in the system",
        )
    user = await service.create(user_in)
    return user

@router.get("/me", response_model=schemas.User)
async def read_user_me(
    session: deps.SessionDep,
    current_user: deps.TokenDep,
) -> Any:
    """
    Get current user.
    """
    # In a real app, deps.get_current_user would return the User object
    # Here we need to fetch it since deps.get_current_user currently returns TokenPayload
    service = UserService(session)
    user = await service.get(int(current_user.sub))
    if not user:
         raise HTTPException(status_code=404, detail="User not found")
    return user
