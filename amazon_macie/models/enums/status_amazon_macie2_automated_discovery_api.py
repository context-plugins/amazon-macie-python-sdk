from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonMacie2AutomatedDiscoveryApi(str, Enum):
    """The current status of automated sensitive data discovery for the account. Possible values are: ENABLED, perform
    automated sensitive data discovery activities for the account; and, DISABLED, don't perform automated sensitive data
    discovery activities for the account."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAmazonMacie2AutomatedDiscoveryApiOrStr: TypeAlias = Annotated[
    StatusAmazonMacie2AutomatedDiscoveryApi | str, open_enum_validator(StatusAmazonMacie2AutomatedDiscoveryApi)
]
