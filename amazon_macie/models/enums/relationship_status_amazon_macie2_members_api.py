from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelationshipStatusAmazonMacie2MembersApi(str, Enum):
    """The current status of the relationship between the account and the administrator account."""

    ENABLED = "Enabled"
    PAUSED = "Paused"
    INVITED = "Invited"
    CREATED = "Created"
    REMOVED = "Removed"
    RESIGNED = "Resigned"
    EMAIL_VERIFICATION_IN_PROGRESS = "EmailVerificationInProgress"
    EMAIL_VERIFICATION_FAILED = "EmailVerificationFailed"
    REGION_DISABLED = "RegionDisabled"
    ACCOUNT_SUSPENDED = "AccountSuspended"

    __str__ = str.__str__


RelationshipStatusAmazonMacie2MembersApiOrStr: TypeAlias = Annotated[
    RelationshipStatusAmazonMacie2MembersApi | str, open_enum_validator(RelationshipStatusAmazonMacie2MembersApi)
]
