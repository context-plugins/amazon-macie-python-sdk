from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .admin_account import AdminAccount, AdminAccountDict


class ListOrganizationAdminAccountsResponse(SdkBaseModel):
    admin_accounts: Optional[list[AdminAccount]] = Field(default=UNSET, alias="adminAccounts")
    """An array of objects, one for each delegated Amazon Macie administrator account for the organization. Only one of
    these accounts can have a status of ENABLED."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListOrganizationAdminAccountsResponseDict(TypedDict):
    admin_accounts: NotRequired[list[AdminAccountDict]]
    next_token: NotRequired[str]
