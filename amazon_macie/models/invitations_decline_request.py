from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvitationsDeclineRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """An array that lists Amazon Web Services account IDs, one for each account that sent an invitation to decline."""


class InvitationsDeclineRequestDict(TypedDict):
    account_ids: list[str]
