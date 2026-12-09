from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionIssuer(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account that owns the entity that was used to get the
    credentials."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the source account, Identity and Access Management (IAM) user, or role that was
    used to get the credentials."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The unique identifier for the entity that was used to get the credentials."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The source of the temporary security credentials, such as Root, IAMUser, or Role."""

    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    """The name or alias of the user or role that issued the session. This value is null if the credentials were
    obtained from a root account that doesn't have an alias."""


class SessionIssuerDict(TypedDict):
    account_id: NotRequired[str]
    arn: NotRequired[str]
    principal_id: NotRequired[str]
    type_: NotRequired[str]
    user_name: NotRequired[str]
