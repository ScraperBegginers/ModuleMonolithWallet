from fastapi import APIRouter, Depends, status

from app.core.uow import UnitOfWork
from app.core.uow_tortoise import TortoiseUnitOfWork
from app.modules.users.application.use_caces import create_user, user_list
from app.modules.users.presentation.schemas import UserCreateRequest, UserResponse

router = APIRouter()

@router.post(
    path="/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_user_endpoint(
        body: UserCreateRequest,
        uow: UnitOfWork = Depends(TortoiseUnitOfWork),
):

    dto = await create_user(
        uow=uow,
        name=body.name
    )

    return UserResponse(**dto.__dict__)

@router.get(
    path="/",
    response_model=list[UserResponse],
    status_code=status.HTTP_200_OK,
)
async def list_user_endpoint(
        uow: UnitOfWork = Depends(TortoiseUnitOfWork),
):
    dtos = await user_list(uow=uow)
    return [UserResponse(**dto.__dict__) for dto in dtos]