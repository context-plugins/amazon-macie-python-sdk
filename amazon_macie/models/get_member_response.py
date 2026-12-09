from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.relationship_status_amazon_macie2_members_api import RelationshipStatusAmazonMacie2MembersApiOrStr


class GetMemberResponse(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID for the account."""

    administrator_account_id: Optional[str] = Field(default=UNSET, alias="administratorAccountId")
    """The Amazon Web Services account ID for the administrator account."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the account."""

    email: Optional[str] = UNSET
    """The email address for the account. This value is null if the account is associated with the administrator account
    through Organizations."""

    invited_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="invitedAt")
    """The date and time, in UTC and extended ISO 8601 format, when an Amazon Macie membership invitation was last sent
    to the account. This value is null if a Macie membership invitation hasn't been sent to the account."""

    master_account_id: Optional[str] = Field(default=UNSET, alias="masterAccountId")
    """(Deprecated) The Amazon Web Services account ID for the administrator account. This property has been replaced by
    the administratorAccountId property and is retained only for backward compatibility."""

    relationship_status: Optional[RelationshipStatusAmazonMacie2MembersApiOrStr] = Field(
        default=UNSET, alias="relationshipStatus"
    )
    """The current status of the relationship between the account and the administrator account."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies which tags (keys and values) are associated with the account in Amazon
    Macie."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in UTC and extended ISO 8601 format, of the most recent change to the status of the
    relationship between the account and the administrator account."""


class GetMemberResponseDict(TypedDict):
    account_id: NotRequired[str]
    administrator_account_id: NotRequired[str]
    arn: NotRequired[str]
    email: NotRequired[str]
    invited_at: NotRequired[RFC3339DateTime]
    master_account_id: NotRequired[str]
    relationship_status: NotRequired[RelationshipStatusAmazonMacie2MembersApiOrStr]
    tags: NotRequired[dict[str, str]]
    updated_at: NotRequired[RFC3339DateTime]
