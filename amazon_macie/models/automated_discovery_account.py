from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_macie2_automated_discovery_api import StatusAmazonMacie2AutomatedDiscoveryApiOrStr


class AutomatedDiscoveryAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the account."""

    status: Optional[StatusAmazonMacie2AutomatedDiscoveryApiOrStr] = UNSET
    """The current status of automated sensitive data discovery for the account. Possible values are: ENABLED, perform
    automated sensitive data discovery activities for the account; and, DISABLED, don't perform automated sensitive data
    discovery activities for the account."""


class AutomatedDiscoveryAccountDict(TypedDict):
    account_id: NotRequired[str]
    status: NotRequired[StatusAmazonMacie2AutomatedDiscoveryApiOrStr]
