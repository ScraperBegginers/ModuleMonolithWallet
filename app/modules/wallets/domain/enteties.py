from dataclasses import dataclass
from decimal import Decimal
from enum import StrEnum
from typing import Optional

from app.core.constants import MAX_DEPOSIT
from app.modules.wallets.domain.errors import MaxDeposit, MinDeposit, \
    WithdrawalDontEnoughBalance, DontEnoughBalanceForTransfer
from app.modules.wallets.domain.value_objects import WalletId


class Currency(StrEnum):
    USD = "USD"

@dataclass
class Wallet:
    id: Optional[WalletId]
    user_id: int
    balance: Decimal
    currency: Currency

    @classmethod
    def create(cls, user_id: int, currency: Currency) -> "Wallet":
        return cls(
            id=None,
            user_id=user_id,
            balance=Decimal("0"),
            currency=currency
        )

    def deposit(self, amount: Decimal) -> None:
        if amount > MAX_DEPOSIT:
            raise MaxDeposit(f"max deposit: {MAX_DEPOSIT}")

        if amount <= Decimal("0"):
            raise MinDeposit("min deposit must be positive")

        self.balance += amount

    def withdraw(self, amount: Decimal) -> None:

        if amount > self.balance:
            raise WithdrawalDontEnoughBalance()

        self.balance -= amount

    def transfer(self, amount: Decimal, to_wallet: "Wallet") -> None:

        if amount > self.balance:
            raise DontEnoughBalanceForTransfer()


        self.balance -= amount

        to_wallet.deposit(amount)