from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserIdentityRoot(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the principal that performed the action. The last section of the ARN contains
    the name of the user or role that performed the action."""

    principal_id: Optional[str] = Field(default=UNSET, alias="principalId")
    """The unique identifier for the entity that performed the action."""


class UserIdentityRootDict(TypedDict):
    account_id: NotRequired[str]
    arn: NotRequired[str]
    principal_id: NotRequired[str]
