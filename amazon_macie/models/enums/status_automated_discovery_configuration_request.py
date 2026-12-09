from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAutomatedDiscoveryConfigurationRequest(str, Enum):
    """The new status of automated sensitive data discovery for the organization or account. Valid values are: ENABLED,
    start or resume all automated sensitive data discovery activities; and, DISABLED, stop performing all automated
    sensitive data discovery activities. If you specify DISABLED for an administrator account, you also disable
    automated sensitive data discovery for all member accounts in the organization."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAutomatedDiscoveryConfigurationRequestOrStr: TypeAlias = Annotated[
    StatusAutomatedDiscoveryConfigurationRequest | str,
    open_enum_validator(StatusAutomatedDiscoveryConfigurationRequest),
]
