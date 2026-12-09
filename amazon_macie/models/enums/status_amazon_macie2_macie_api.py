from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonMacie2MacieApi(str, Enum):
    """The current status of the Amazon Macie account. Possible values are: PAUSED, the account is enabled but all Macie
    activities are suspended (paused) for the account; and, ENABLED, the account is enabled and all Macie activities are
    enabled for the account."""

    PAUSED = "PAUSED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusAmazonMacie2MacieApiOrStr: TypeAlias = Annotated[
    StatusAmazonMacie2MacieApi | str, open_enum_validator(StatusAmazonMacie2MacieApi)
]
