from typing import Protocol, runtime_checkable

from app.modules.users.domain.interfaces import UserRepositoryProtocol
from app.modules.wallets.domain.interfaces import WalletRepositoryProtocol


@runtime_checkable
class UnitOfWork(Protocol):
    users: UserRepositoryProtocol
    wallets: WalletRepositoryProtocol
    #transactions: TransactionRepositoryProtocol

    async def __aenter__(self) -> "UnitOfWork": ...
    async def __aexit__(self, exc_type, exc, tb) -> None: ...
    async def commit(self) -> None: ...
    async def rollback(self) -> None: ...
