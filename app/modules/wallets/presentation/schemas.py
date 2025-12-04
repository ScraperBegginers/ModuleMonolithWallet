from decimal import Decimal

from pydantic import BaseModel, condecimal

from app.core.constants import DECIMAL_PLACES, NAME_LENGTH


class WalletResponse(BaseModel):
    id: int
    user_id: int
    balance: Decimal
    currency: str

class WalletBalanceRequest(BaseModel):
    wallet_id: int
    amount: condecimal(gt=0, max_digits=NAME_LENGTH, decimal_places=DECIMAL_PLACES)

class WalletTransferRequest(BaseModel):
    from_wallet_id: int
    to_wallet_id: int
    amount: condecimal(gt=0, max_digits=NAME_LENGTH, decimal_places=DECIMAL_PLACES)

class WalletTransferResponse(BaseModel):
    from_user_id: int
    to_user_id: int
    amount: Decimal