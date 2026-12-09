from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FindingPublishingFrequencyMacieRequest(str, Enum):
    """Specifies how often to publish updates to policy findings for the account. This includes publishing updates to
    Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events)."""

    FIFTEEN_MINUTES = "FIFTEEN_MINUTES"
    ONE_HOUR = "ONE_HOUR"
    SIX_HOURS = "SIX_HOURS"

    __str__ = str.__str__


FindingPublishingFrequencyMacieRequestOrStr: TypeAlias = Annotated[
    FindingPublishingFrequencyMacieRequest | str, open_enum_validator(FindingPublishingFrequencyMacieRequest)
]
