from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.finding_publishing_frequency_macie_request import FindingPublishingFrequencyMacieRequestOrStr
from .enums.status_macie_request import StatusMacieRequestOrStr


class MacieRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive token that you provide to ensure the idempotency of the request."""

    finding_publishing_frequency: Optional[FindingPublishingFrequencyMacieRequestOrStr] = Field(
        default=UNSET, alias="findingPublishingFrequency"
    )
    """Specifies how often to publish updates to policy findings for the account. This includes publishing updates to
    Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events)."""

    status: Optional[StatusMacieRequestOrStr] = UNSET
    """Specifies the new status for the account. To enable Amazon Macie and start all Macie activities for the account,
    set this value to ENABLED."""


class MacieRequestDict(TypedDict):
    client_token: NotRequired[str]
    finding_publishing_frequency: NotRequired[FindingPublishingFrequencyMacieRequestOrStr]
    status: NotRequired[StatusMacieRequestOrStr]
