from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """The error code for the error that caused the request to fail for the account (accountId). Possible values are:
    ACCOUNT_NOT_FOUND, the account doesn't exist or you're not the Amazon Macie administrator for the account; and,
    ACCOUNT_PAUSED, Macie isn't enabled for the account in the current Amazon Web Services Region."""

    ACCOUNT_PAUSED = "ACCOUNT_PAUSED"
    ACCOUNT_NOT_FOUND = "ACCOUNT_NOT_FOUND"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
