from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class CreateInvitationsResponse(SdkBaseModel):
    unprocessed_accounts: Optional[list[UnprocessedAccount]] = Field(default=UNSET, alias="unprocessedAccounts")
    """An array of objects, one for each account whose invitation hasn't been processed. Each object identifies the
    account and explains why the invitation hasn't been processed for the account."""


class CreateInvitationsResponseDict(TypedDict):
    unprocessed_accounts: NotRequired[list[UnprocessedAccountDict]]
