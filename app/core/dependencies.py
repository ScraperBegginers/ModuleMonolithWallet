from app.core.uow import UnitOfWork
from app.core.uow_tortoise import TortoiseUnitOfWork


def get_uow() -> UnitOfWork:
    return TortoiseUnitOfWork()