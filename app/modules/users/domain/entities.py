from dataclasses import dataclass

from app.core.constants import NAME_LENGTH
from app.modules.users.domain.errors import UserNameNotFoundError, UserNameLengthError
from app.modules.users.domain.value_objects import UserId
from typing import Optional

@dataclass
class User:
    id: Optional[UserId]
    name: str

    @classmethod
    def create(cls, name: str):
        name = name.strip()

        if not name:
            raise UserNameNotFoundError("name cannot be empty")

        if len(name) > NAME_LENGTH:
            raise UserNameLengthError(f"length of username must be less than {NAME_LENGTH}")

        return cls(
            id=None,
            name=name
        )