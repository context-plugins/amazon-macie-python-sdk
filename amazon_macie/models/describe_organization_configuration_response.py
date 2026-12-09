from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeOrganizationConfigurationResponse(SdkBaseModel):
    auto_enable: Optional[bool] = Field(default=UNSET, alias="autoEnable")
    """Specifies whether Amazon Macie is enabled automatically for accounts that are added to the organization."""

    max_account_limit_reached: Optional[bool] = Field(default=UNSET, alias="maxAccountLimitReached")
    """Specifies whether the maximum number of Amazon Macie member accounts are part of the organization."""


class DescribeOrganizationConfigurationResponseDict(TypedDict):
    auto_enable: NotRequired[bool]
    max_account_limit_reached: NotRequired[bool]
