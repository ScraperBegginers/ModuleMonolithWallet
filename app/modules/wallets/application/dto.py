from dataclasses import dataclass
from decimal import Decimal

from app.modules.wallets.domain.enteties import Wallet


@dataclass
class WalletReadDTO:
    id: int
    user_id: int
    balance: Decimal
    currency: str

    @classmethod
    def from_entity(cls, entity: Wallet):
        return cls(
            id=int(entity.id),
            user_id=int(entity.user_id),
            balance=entity.balance,
            currency=str(entity.currency),
        )

@dataclass
class WalletTransferDTO:
    from_user_id: int
    to_user_id: int
    amount: Decimal