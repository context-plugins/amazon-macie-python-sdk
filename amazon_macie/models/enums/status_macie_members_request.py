from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMacieMembersRequest(str, Enum):
    """Specifies the new status for the account. Valid values are: ENABLED, resume all Amazon Macie activities for the
    account; and, PAUSED, suspend all Macie activities for the account."""

    PAUSED = "PAUSED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusMacieMembersRequestOrStr: TypeAlias = Annotated[
    StatusMacieMembersRequest | str, open_enum_validator(StatusMacieMembersRequest)
]
