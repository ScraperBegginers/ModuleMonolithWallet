from  dataclasses import dataclass
from typing import Optional

from app.modules.users.domain.entities import User
from app.modules.users.domain.value_objects import UserId


@dataclass
class UserReadDTO:
    id: Optional[UserId]
    name: str

    @classmethod
    def from_entity(cls, user: User):
        return cls(
            id=user.id,
            name=user.name
        )