from decimal import Decimal

from app.core.uow import UnitOfWork
from app.modules.users.domain.value_objects import UserId
from app.modules.wallets.application.dto import WalletReadDTO, WalletTransferDTO
from app.modules.wallets.application.errors import WalletNotFound, CannotTransferSelf
from app.modules.wallets.domain.enteties import Wallet


async def get_wallet_by_user_id(
        user_id: int,
        uow: UnitOfWork
) -> WalletReadDTO:
    async with uow:

        wallet = await uow.wallets.get_by_user_id(user_id=UserId(user_id))

        if not wallet:
            raise WalletNotFound(f"Wallet with user_id {user_id} not found")

        return WalletReadDTO.from_entity(wallet)

async def wallet_deposit(
        wallet_id: int,
        amount: Decimal,
        uow: UnitOfWork
) -> WalletReadDTO:
    async with uow:
        wallet = await uow.wallets.get_by_wallet_id(wallet_id=wallet_id)

        if not wallet:
            raise WalletNotFound(f"Wallet with id {wallet_id} not found")

        wallet.deposit(
            amount=amount
        )

        await uow.wallets.save(wallet=wallet)

        return WalletReadDTO.from_entity(wallet)

async def wallet_withdraw(
        wallet_id: int,
        amount: Decimal,
        uow: UnitOfWork
) -> WalletReadDTO:
    async with uow:
        wallet = await uow.wallets.get_by_wallet_id(wallet_id=wallet_id)

        if not wallet:
            raise WalletNotFound(f"Wallet with id {wallet_id} not found")

        wallet.withdraw(
            amount=amount
        )

        await uow.wallets.save(wallet=wallet)

        return WalletReadDTO.from_entity(wallet)

async def wallet_transfer_balance(
        from_wallet_id: int,
        to_wallet_id: int,
        amount: Decimal,
        uow: UnitOfWork
) -> WalletTransferDTO:
    async with uow:
        from_wallet = await uow.wallets.get_by_wallet_id(wallet_id=from_wallet_id)
        to_wallet = await uow.wallets.get_by_wallet_id(wallet_id=to_wallet_id)

        if not from_wallet or not to_wallet:
            raise WalletNotFound(f"Wallet with id {from_wallet} or {to_wallet} not found")

        if from_wallet == to_wallet:
            raise CannotTransferSelf()

        from_wallet.transfer(
            amount=amount,
            to_wallet=to_wallet
        )

        await uow.wallets.transfer(from_wallet=from_wallet, to_wallet=to_wallet)

        return WalletTransferDTO(
            from_user_id=from_wallet.user_id,
            to_user_id=to_wallet.user_id,
            amount=amount
        )

