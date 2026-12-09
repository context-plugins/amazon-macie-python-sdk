from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamUser(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account that's associated with the IAM user who performed the
    action."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the principal that performed the action. The last section of the ARN contains
    the name of the user who performed the action."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The unique identifier for the IAM user who performed the action."""

    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    """The username of the IAM user who performed the action."""


class IamUserDict(TypedDict):
    account_id: NotRequired[str]
    arn: NotRequired[str]
    principal_id: NotRequired[str]
    user_name: NotRequired[str]
