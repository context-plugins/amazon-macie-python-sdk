from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_amazon_macie2_invitations_api import ErrorCodeAmazonMacie2InvitationsApiOrStr


class UnprocessedAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the account that the request applies to."""

    error_code: Optional[ErrorCodeAmazonMacie2InvitationsApiOrStr] = Field(default=UNSET, alias="errorCode")
    """The source of the issue or delay in processing the request."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The reason why the request hasn't been processed."""


class UnprocessedAccountDict(TypedDict):
    account_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeAmazonMacie2InvitationsApiOrStr]
    error_message: NotRequired[str]
