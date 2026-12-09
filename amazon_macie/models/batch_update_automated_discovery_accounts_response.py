from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_discovery_account_update_error import (
    AutomatedDiscoveryAccountUpdateError,
    AutomatedDiscoveryAccountUpdateErrorDict,
)


class BatchUpdateAutomatedDiscoveryAccountsResponse(SdkBaseModel):
    errors: Optional[list[AutomatedDiscoveryAccountUpdateError]] = UNSET
    """An array of objects, one for each account whose status wasn't changed. Each object identifies the account and
    explains why the status of automated sensitive data discovery wasn't changed for the account. This value is null if
    the request succeeded for all specified accounts."""


class BatchUpdateAutomatedDiscoveryAccountsResponseDict(TypedDict):
    errors: NotRequired[list[AutomatedDiscoveryAccountUpdateErrorDict]]
