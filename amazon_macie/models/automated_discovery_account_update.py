from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_automated_discovery_account_update import StatusAutomatedDiscoveryAccountUpdateOrStr


class AutomatedDiscoveryAccountUpdate(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the account."""

    status: Optional[StatusAutomatedDiscoveryAccountUpdateOrStr] = UNSET
    """The new status of automated sensitive data discovery for the account. Valid values are: ENABLED, perform
    automated sensitive data discovery activities for the account; and, DISABLED, don't perform automated sensitive data
    discovery activities for the account."""


class AutomatedDiscoveryAccountUpdateDict(TypedDict):
    account_id: NotRequired[str]
    status: NotRequired[StatusAutomatedDiscoveryAccountUpdateOrStr]
