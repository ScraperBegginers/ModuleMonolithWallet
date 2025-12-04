from typing import Protocol, Tuple, Optional

from app.modules.wallets.domain.enteties import Wallet


class WalletRepositoryProtocol(Protocol):

    async def create(self, user_id: int) -> Wallet: ...

    async def get_by_user_id(self, user_id: int) -> Optional[Wallet]: ...

    async def get_by_wallet_id(self, wallet_id: int) -> Optional[Wallet]: ...

    async def save(self, wallet: Wallet) -> Optional[Wallet]: ...

    async def transfer(self, from_wallet: Wallet, to_wallet: Wallet) -> Tuple[Wallet, Wallet]: ...

