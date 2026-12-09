from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.finding_publishing_frequency_macie_request import FindingPublishingFrequencyMacieRequestOrStr
from .enums.status_macie_request_update_macie_session import StatusMacieRequestUpdateMacieSessionOrStr


class MacieRequestUpdateMacieSession(SdkBaseModel):
    finding_publishing_frequency: Optional[FindingPublishingFrequencyMacieRequestOrStr] = Field(
        default=UNSET, alias="findingPublishingFrequency"
    )
    """Specifies how often to publish updates to policy findings for the account. This includes publishing updates to
    Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events)."""

    status: Optional[StatusMacieRequestUpdateMacieSessionOrStr] = UNSET
    """Specifies a new status for the account. Valid values are: ENABLED, resume all Amazon Macie activities for the
    account; and, PAUSED, suspend all Macie activities for the account."""


class MacieRequestUpdateMacieSessionDict(TypedDict):
    finding_publishing_frequency: NotRequired[FindingPublishingFrequencyMacieRequestOrStr]
    status: NotRequired[StatusMacieRequestUpdateMacieSessionOrStr]
