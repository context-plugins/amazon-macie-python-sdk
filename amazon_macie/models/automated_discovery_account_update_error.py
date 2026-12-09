from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class AutomatedDiscoveryAccountUpdateError(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the account that the request applied to."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """The error code for the error that caused the request to fail for the account (accountId). Possible values are:
    ACCOUNT_NOT_FOUND, the account doesn't exist or you're not the Amazon Macie administrator for the account; and,
    ACCOUNT_PAUSED, Macie isn't enabled for the account in the current Amazon Web Services Region."""


class AutomatedDiscoveryAccountUpdateErrorDict(TypedDict):
    account_id: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
