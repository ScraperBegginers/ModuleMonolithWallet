from typing import List, Optional

from tortoise.backends.base.client import BaseDBAsyncClient

from app.modules.users.domain.entities import User
from app.modules.users.domain.interfaces import UserRepositoryProtocol
from app.modules.users.domain.value_objects import UserId
from app.modules.users.infrastructure.models import UserModel


class TortoiseUserRepository(UserRepositoryProtocol):

    def __init__(self, using_db: Optional[BaseDBAsyncClient] = None) -> None:
        self._db = using_db

    @staticmethod
    def _entities_from_model(model: UserModel) -> User:
        return User(
            id=UserId(model.id),
            name=model.name
        )

    async def add(self, user: User) -> User:

        model = await UserModel.create(
            name=user.name,
            using_db=self._db
        )

        return self._entities_from_model(model=model)

    async def list_all(self) -> List[User]:
        models = await UserModel.all()
        return [self._entities_from_model(model) for model in models]