from __future__ import annotations

from typing import Optional

from tortoise.backends.base.client import BaseDBAsyncClient
from tortoise.transactions import in_transaction

from app.core.uow import UnitOfWork
from app.modules.users.infrastructure.repositories import TortoiseUserRepository
from app.modules.wallets.infrastructure.repositories import TortoiseWalletRepository


class TortoiseUnitOfWork(UnitOfWork):

    def __init__(self) -> None:
        self._db: Optional[BaseDBAsyncClient] = None
        self._tx_cm = None

        self.users: TortoiseUserRepository
        self.wallets: TortoiseWalletRepository

    async def __aenter__(self) -> "TortoiseUnitOfWork":
        self._tx_cm = in_transaction()
        self._db = await self._tx_cm.__aenter__()

        self.users = TortoiseUserRepository(using_db=self._db)
        self.wallets = TortoiseWalletRepository(using_db=self._db)

        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        await self._tx_cm.__aexit__(exc_type, exc, tb)
        self._db = None
        self._tx_cm = None

    async def commit(self) -> None:
        return None

    async def rollback(self) -> None:
        raise RuntimeError("Manual rollback not implemented for TortoiseUnitOfWork")
