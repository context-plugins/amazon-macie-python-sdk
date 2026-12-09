from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RelationshipStatus(str, Enum):
    """The status of the relationship between the account that sent the invitation and the account that received the
    invitation."""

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


RelationshipStatusOrStr: TypeAlias = Annotated[RelationshipStatus | str, open_enum_validator(RelationshipStatus)]
