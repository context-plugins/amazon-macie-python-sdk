from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class AdminAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the account."""

    status: Optional[StatusOrStr] = UNSET
    """The current status of the account as the delegated Amazon Macie administrator account for the organization."""


class AdminAccountDict(TypedDict):
    account_id: NotRequired[str]
    status: NotRequired[StatusOrStr]
