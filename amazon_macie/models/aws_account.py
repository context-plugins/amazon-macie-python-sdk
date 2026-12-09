from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The unique identifier for the entity that performed the action."""


class AwsAccountDict(TypedDict):
    account_id: NotRequired[str]
    principal_id: NotRequired[str]
