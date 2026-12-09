from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_discovery_account_update import AutomatedDiscoveryAccountUpdate, AutomatedDiscoveryAccountUpdateDict


class AutomatedDiscoveryAccountsRequest(SdkBaseModel):
    accounts: Optional[list[AutomatedDiscoveryAccountUpdate]] = UNSET
    """An array of objects, one for each account to change the status of automated sensitive data discovery for. Each
    object specifies the Amazon Web Services account ID for an account and a new status for that account."""


class AutomatedDiscoveryAccountsRequestDict(TypedDict):
    accounts: NotRequired[list[AutomatedDiscoveryAccountUpdateDict]]
