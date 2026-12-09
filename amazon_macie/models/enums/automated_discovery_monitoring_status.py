from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutomatedDiscoveryMonitoringStatus(str, Enum):
    """Specifies whether automated sensitive data discovery is currently configured to analyze objects in the bucket.
    Possible values are: MONITORED, the bucket is included in analyses; and, NOT_MONITORED, the bucket is excluded from
    analyses. If automated sensitive data discovery is disabled for your account, this value is NOT_MONITORED."""

    MONITORED = "MONITORED"
    NOT_MONITORED = "NOT_MONITORED"

    __str__ = str.__str__


AutomatedDiscoveryMonitoringStatusOrStr: TypeAlias = Annotated[
    AutomatedDiscoveryMonitoringStatus | str, open_enum_validator(AutomatedDiscoveryMonitoringStatus)
]
