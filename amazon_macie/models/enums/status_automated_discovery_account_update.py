from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAutomatedDiscoveryAccountUpdate(str, Enum):
    """The new status of automated sensitive data discovery for the account. Valid values are: ENABLED, perform
    automated sensitive data discovery activities for the account; and, DISABLED, don't perform automated sensitive data
    discovery activities for the account."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAutomatedDiscoveryAccountUpdateOrStr: TypeAlias = Annotated[
    StatusAutomatedDiscoveryAccountUpdate | str, open_enum_validator(StatusAutomatedDiscoveryAccountUpdate)
]
