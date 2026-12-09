from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEnableOrganizationMembers(str, Enum):
    """Specifies whether automated sensitive data discovery is enabled automatically for accounts in the organization.
    Possible values are: ALL, enable it for all existing accounts and new member accounts; NEW, enable it only for new
    member accounts; and, NONE, don't enable it for any accounts."""

    ALL = "ALL"
    NEW = "NEW"
    NONE = "NONE"

    __str__ = str.__str__


AutoEnableOrganizationMembersOrStr: TypeAlias = Annotated[
    AutoEnableOrganizationMembers | str, open_enum_validator(AutoEnableOrganizationMembers)
]
