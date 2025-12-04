from tortoise import fields, Model

from app.core.constants import DECIMAL_PLACES, DECIMAL_MAX_DIGITS
from app.modules.wallets.domain.enteties import Currency


class WalletModel(Model):
    id = fields.IntField(pk=True)
    user = fields.OneToOneField(
        model_name="models.UserModel",
        related_name="wallet"
    )
    balance = fields.DecimalField(max_digits=DECIMAL_MAX_DIGITS, decimal_places=DECIMAL_PLACES, default=0)
    currency = fields.CharEnumField(enum_type=Currency, default=Currency.USD)

    class Meta:
        table = 'wallets'
