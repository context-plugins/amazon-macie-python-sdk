from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_discovery_account import AutomatedDiscoveryAccount, AutomatedDiscoveryAccountDict


class ListAutomatedDiscoveryAccountsResponse(SdkBaseModel):
    items: Optional[list[AutomatedDiscoveryAccount]] = UNSET
    """An array of objects, one for each account specified in the request. Each object specifies the Amazon Web Services
    account ID for an account and the current status of automated sensitive data discovery for that account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListAutomatedDiscoveryAccountsResponseDict(TypedDict):
    items: NotRequired[list[AutomatedDiscoveryAccountDict]]
    next_token: NotRequired[str]
