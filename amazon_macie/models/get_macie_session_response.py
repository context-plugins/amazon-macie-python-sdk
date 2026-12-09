from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.finding_publishing_frequency import FindingPublishingFrequencyOrStr
from .enums.status_amazon_macie2_macie_api import StatusAmazonMacie2MacieApiOrStr


class GetMacieSessionResponse(SdkBaseModel):
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the Amazon Macie account was created."""

    finding_publishing_frequency: Optional[FindingPublishingFrequencyOrStr] = Field(
        default=UNSET, alias="findingPublishingFrequency"
    )
    """The frequency with which Amazon Macie publishes updates to policy findings for the account. This includes
    publishing updates to Security Hub and Amazon EventBridge (formerly Amazon CloudWatch Events)."""

    service_role: Optional[str] = Field(default=UNSET, alias="serviceRole")
    """The Amazon Resource Name (ARN) of the service-linked role that allows Amazon Macie to monitor and analyze data in
    Amazon Web Services resources for the account."""

    status: Optional[StatusAmazonMacie2MacieApiOrStr] = UNSET
    """The current status of the Amazon Macie account. Possible values are: PAUSED, the account is enabled but all Macie
    activities are suspended (paused) for the account; and, ENABLED, the account is enabled and all Macie activities are
    enabled for the account."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in UTC and extended ISO 8601 format, of the most recent change to the status or configuration
    settings for the Amazon Macie account."""


class GetMacieSessionResponseDict(TypedDict):
    created_at: NotRequired[RFC3339DateTime]
    finding_publishing_frequency: NotRequired[FindingPublishingFrequencyOrStr]
    service_role: NotRequired[str]
    status: NotRequired[StatusAmazonMacie2MacieApiOrStr]
    updated_at: NotRequired[RFC3339DateTime]
