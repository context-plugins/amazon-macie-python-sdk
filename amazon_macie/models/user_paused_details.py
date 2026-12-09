from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UserPausedDetails(SdkBaseModel):
    job_expires_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="jobExpiresAt")
    """The date and time, in UTC and extended ISO 8601 format, when the job or job run will expire and be cancelled if
    you don't resume it first."""

    job_imminent_expiration_health_event_arn: Optional[str] = Field(
        default=UNSET, alias="jobImminentExpirationHealthEventArn"
    )
    """The Amazon Resource Name (ARN) of the Health event that Amazon Macie sent to notify you of the job or job run's
    pending expiration and cancellation. This value is null if a job has been paused for less than 23 days."""

    job_paused_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="jobPausedAt")
    """The date and time, in UTC and extended ISO 8601 format, when you paused the job."""


class UserPausedDetailsDict(TypedDict):
    job_expires_at: NotRequired[RFC3339DateTime]
    job_imminent_expiration_health_event_arn: NotRequired[str]
    job_paused_at: NotRequired[RFC3339DateTime]
