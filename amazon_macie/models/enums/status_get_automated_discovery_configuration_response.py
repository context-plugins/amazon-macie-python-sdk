from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetAutomatedDiscoveryConfigurationResponse(str, Enum):
    """The current status of automated sensitive data discovery for the organization or account. Possible values are:
    ENABLED, use the specified settings to perform automated sensitive data discovery activities; and, DISABLED, don't
    perform automated sensitive data discovery activities."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusGetAutomatedDiscoveryConfigurationResponseOrStr: TypeAlias = Annotated[
    StatusGetAutomatedDiscoveryConfigurationResponse | str,
    open_enum_validator(StatusGetAutomatedDiscoveryConfigurationResponse),
]
