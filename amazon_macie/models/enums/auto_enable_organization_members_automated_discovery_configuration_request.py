from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoEnableOrganizationMembersAutomatedDiscoveryConfigurationRequest(str, Enum):
    """Specifies whether to automatically enable automated sensitive data discovery for accounts in the organization.
    Valid values are: ALL (default), enable it for all existing accounts and new member accounts; NEW, enable it only
    for new member accounts; and, NONE, don't enable it for any accounts. If you specify NEW or NONE, automated
    sensitive data discovery continues to be enabled for any existing accounts that it's currently enabled for. To
    enable or disable it for individual member accounts, specify NEW or NONE, and then enable or disable it for each
    account by using the BatchUpdateAutomatedDi"""

    ALL = "ALL"
    NEW = "NEW"
    NONE = "NONE"

    __str__ = str.__str__


AutoEnableOrganizationMembersAutomatedDiscoveryConfigurationRequestOrStr: TypeAlias = Annotated[
    AutoEnableOrganizationMembersAutomatedDiscoveryConfigurationRequest | str,
    open_enum_validator(AutoEnableOrganizationMembersAutomatedDiscoveryConfigurationRequest),
]
