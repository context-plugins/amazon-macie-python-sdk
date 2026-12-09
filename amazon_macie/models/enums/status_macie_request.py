from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMacieRequest(str, Enum):
    """Specifies the new status for the account. To enable Amazon Macie and start all Macie activities for the account,
    set this value to ENABLED."""

    PAUSED = "PAUSED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusMacieRequestOrStr: TypeAlias = Annotated[StatusMacieRequest | str, open_enum_validator(StatusMacieRequest)]
