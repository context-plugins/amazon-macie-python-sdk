from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .unprocessed_account import UnprocessedAccount, UnprocessedAccountDict


class DeclineInvitationsResponse(SdkBaseModel):
    unprocessed_accounts: Optional[list[UnprocessedAccount]] = Field(default=UNSET, alias="unprocessedAccounts")
    """An array of objects, one for each account whose invitation hasn't been declined. Each object identifies the
    account and explains why the request hasn't been processed for that account."""


class DeclineInvitationsResponseDict(TypedDict):
    unprocessed_accounts: NotRequired[list[UnprocessedAccountDict]]
