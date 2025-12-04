from typing import Optional, Tuple

from tortoise.backends.base.client import BaseDBAsyncClient

from app.modules.users.domain.value_objects import UserId
from app.modules.wallets.domain.enteties import Wallet, Currency
from app.modules.wallets.domain.interfaces import WalletRepositoryProtocol
from app.modules.wallets.infrastructure.models import WalletModel


class TortoiseWalletRepository(WalletRepositoryProtocol):

    def __init__(self, using_db: Optional[BaseDBAsyncClient]) -> None:
        self._db = using_db

    @staticmethod
    def _entity_from_model(model: WalletModel) -> Wallet:
        return Wallet(
            id=model.id,
            user_id=model.user_id,
            balance=model.balance,
            currency=model.currency,
        )

    async def _get_wallet_for_update(self, wallet_id: int) -> WalletModel:
        model = await WalletModel.select_for_update(using_db=self._db).get_or_none(id=wallet_id)
        return model

    async def create(self, user_id: int) -> Wallet:
        model = await WalletModel.create(
            user_id=user_id,
            currency=Currency.USD,
            using_db=self._db
        )

        return self._entity_from_model(model)

    async def get_by_user_id(self, user_id: int) -> Optional[Wallet]:

        model = await WalletModel.get_or_none(user_id=user_id)

        if not model:
            return None

        return self._entity_from_model(model)

    async def get_by_wallet_id(self, wallet_id: int) -> Optional[Wallet]:
        model = await WalletModel.get_or_none(id=wallet_id)

        if not model:
            return None

        return self._entity_from_model(model)

    async def save(self, wallet: Wallet) -> Optional[Wallet]:

        model = await self._get_wallet_for_update(wallet_id=wallet.id)

        if not model:
            return None

        model.balance = wallet.balance

        await model.save(using_db=self._db)

        return self._entity_from_model(model)

    async def transfer(self, from_wallet: Wallet, to_wallet: Wallet) -> Tuple[Wallet, Wallet]:

        model_from = await self._get_wallet_for_update(wallet_id=from_wallet.id)
        model_to = await self._get_wallet_for_update(wallet_id=to_wallet.id)

        model_from.balance = from_wallet.balance
        model_to.balance = to_wallet.balance

        await model_from.save(using_db=self._db)
        await model_to.save(using_db=self._db)

        return self._entity_from_model(model_from), self._entity_from_model(model_to)



