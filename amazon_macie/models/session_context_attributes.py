from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SessionContextAttributes(SdkBaseModel):
    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date and time, in UTC and ISO 8601 format, when the credentials were issued."""

    mfa_authenticated: Optional[bool] = Field(default=UNSET, alias="mfaAuthenticated")
    """Specifies whether the credentials were authenticated with a multi-factor authentication (MFA) device."""


class SessionContextAttributesDict(TypedDict):
    creation_date: NotRequired[RFC3339DateTime]
    mfa_authenticated: NotRequired[bool]
