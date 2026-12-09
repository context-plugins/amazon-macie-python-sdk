from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .usage_by_account import UsageByAccount, UsageByAccountDict


class UsageRecord(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account that the data applies to."""

    automated_discovery_free_trial_start_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="automatedDiscoveryFreeTrialStartDate"
    )
    """The date and time, in UTC and extended ISO 8601 format, when the free trial of automated sensitive data discovery
    started for the account. This value is null if automated sensitive data discovery hasn't been enabled for the
    account."""

    free_trial_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="freeTrialStartDate")
    """The date and time, in UTC and extended ISO 8601 format, when the Amazon Macie free trial started for the
    account."""

    usage: Optional[list[UsageByAccount]] = UNSET
    """An array of objects that contains usage data and quotas for the account. Each object contains the data for a
    specific usage metric and the corresponding quota."""


class UsageRecordDict(TypedDict):
    account_id: NotRequired[str]
    automated_discovery_free_trial_start_date: NotRequired[RFC3339DateTime]
    free_trial_start_date: NotRequired[RFC3339DateTime]
    usage: NotRequired[list[UsageByAccountDict]]
