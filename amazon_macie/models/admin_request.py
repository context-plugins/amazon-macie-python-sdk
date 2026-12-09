from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AdminRequest(SdkBaseModel):
    admin_account_id: str = Field(alias="adminAccountId")
    """The Amazon Web Services account ID for the account to designate as the delegated Amazon Macie administrator
    account for the organization."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive token that you provide to ensure the idempotency of the request."""


class AdminRequestDict(TypedDict):
    admin_account_id: str
    client_token: NotRequired[str]
