from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_context import SessionContext, SessionContextDict


class FederatedUser(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="accessKeyId")
    """The Amazon Web Services access key ID that identifies the credentials."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account that owns the entity that was used to get the
    credentials."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the entity that was used to get the credentials."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The unique identifier for the entity that was used to get the credentials."""

    session_context: Optional[SessionContext] = Field(default=UNSET, alias="sessionContext")


class FederatedUserDict(TypedDict):
    access_key_id: NotRequired[str]
    account_id: NotRequired[str]
    arn: NotRequired[str]
    principal_id: NotRequired[str]
    session_context: NotRequired[SessionContextDict]
