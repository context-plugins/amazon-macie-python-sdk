from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The current status of the account as the delegated Amazon Macie administrator account for the organization."""

    ENABLED = "ENABLED"
    DISABLING_IN_PROGRESS = "DISABLING_IN_PROGRESS"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
