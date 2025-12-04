from fastapi import APIRouter, status, Depends, HTTPException

from app.core.uow import UnitOfWork
from app.core.uow_tortoise import TortoiseUnitOfWork
from app.modules.wallets.application.errors import WalletNotFound
from app.modules.wallets.application.use_caces import get_wallet_by_user_id, wallet_deposit, wallet_withdraw, \
    wallet_transfer_balance
from app.modules.wallets.domain.errors import WithdrawalDontEnoughBalance, BalanceOperationMinimal, \
    DontEnoughBalanceForTransfer
from app.modules.wallets.presentation.schemas import WalletResponse, WalletBalanceRequest, WalletTransferRequest, \
    WalletTransferResponse

router = APIRouter()


@router.get(
    path="/{user_id}",
    status_code=status.HTTP_200_OK,
    response_model=WalletResponse
)
async def wallet_by_user_id_endpoint(
        user_id: int,
        uow: UnitOfWork = Depends(TortoiseUnitOfWork),
):
    try:
        dto = await get_wallet_by_user_id(user_id=user_id, uow=uow)
    except WalletNotFound as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

    return WalletResponse(
        **dto.__dict__
    )


@router.post(
    path="/deposit",
    status_code=status.HTTP_200_OK,
    response_model=WalletResponse
)
async def wallet_deposit_endpoint(
        body: WalletBalanceRequest,
        uow: UnitOfWork = Depends(TortoiseUnitOfWork)
):
    dto = await wallet_deposit(wallet_id=body.wallet_id, amount=body.amount, uow=uow)

    return WalletResponse(
        **dto.__dict__
    )


@router.post(
    path="/withdraw",
    status_code=status.HTTP_200_OK,
    response_model=WalletResponse
)
async def wallet_withdrawal_endpoint(
        body: WalletBalanceRequest,
        uow: UnitOfWork = Depends(TortoiseUnitOfWork)
):
    try:
        dto = await wallet_withdraw(wallet_id=body.wallet_id, amount=body.amount, uow=uow)
    except WithdrawalDontEnoughBalance:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Dont enough balance for withdrawal")
    except BalanceOperationMinimal:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The minimum withdrawal amount is 1")

    return WalletResponse(
        **dto.__dict__
    )


@router.post(
    path="/transfer",
    status_code=status.HTTP_200_OK,
    response_model=WalletTransferResponse
)
async def wallet_transfer_endpoint(
        body: WalletTransferRequest,
        uow: UnitOfWork = Depends(TortoiseUnitOfWork)
):
    try:
        dto = await wallet_transfer_balance(
            from_wallet_id=body.from_wallet_id, to_wallet_id=body.to_wallet_id, amount=body.amount, uow=uow
        )
    except BalanceOperationMinimal:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="The minimum transfer amount is 1")
    except DontEnoughBalanceForTransfer:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="You dont dont enough balance for transfer")

    return WalletTransferResponse(
        **dto.__dict__
    )
