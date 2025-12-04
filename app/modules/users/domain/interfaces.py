from typing import runtime_checkable, Protocol, List

from app.modules.users.domain.entities import User


@runtime_checkable
class UserRepositoryProtocol(Protocol):

    async def add(self, user: User) -> User: ...

    async def list_all(self) -> List[User]: ...
