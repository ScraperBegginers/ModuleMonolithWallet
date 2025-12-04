from tortoise import Model, fields

from app.core.constants import NAME_LENGTH
from app.modules.wallets.infrastructure.models import WalletModel


class UserModel(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=NAME_LENGTH)
    wallet: fields.OneToOneRelation["WalletModel"]

    class Meta:
        table = 'users'