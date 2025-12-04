from typing import List

from app.core.uow import UnitOfWork
from app.modules.users.application.dto import UserReadDTO
from app.modules.users.domain.entities import User

async def create_user(
        name: str,
        uow: UnitOfWork
) -> UserReadDTO:
    async with uow:
        user = User.create(name=name)

        saved_user = await uow.users.add(user)
        await uow.wallets.create(user_id=saved_user.id)

        return UserReadDTO.from_entity(saved_user)


async def user_list(
        uow: UnitOfWork
) -> List[UserReadDTO]:
    async with uow:
        users = await uow.users.list_all()

        return [UserReadDTO.from_entity(user) for user in users]
