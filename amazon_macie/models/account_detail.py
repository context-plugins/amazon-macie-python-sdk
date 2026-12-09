from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccountDetail(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID for the account."""

    email: str
    """The email address for the account."""


class AccountDetailDict(TypedDict):
    account_id: str
    email: str
