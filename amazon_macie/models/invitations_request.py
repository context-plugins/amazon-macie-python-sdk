from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvitationsRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """An array that lists Amazon Web Services account IDs, one for each account to send the invitation to."""

    disable_email_notification: Optional[bool] = Field(default=UNSET, alias="disableEmailNotification")
    """Specifies whether to send the invitation as an email message. If this value is false, Amazon Macie sends the
    invitation (as an email message) to the email address that you specified for the recipient's account when you
    associated the account with your account. The default value is false."""

    message: Optional[str] = UNSET
    """Custom text to include in the email message that contains the invitation. The text can contain as many as 80
    alphanumeric characters."""


class InvitationsRequestDict(TypedDict):
    account_ids: list[str]
    disable_email_notification: NotRequired[bool]
    message: NotRequired[str]
