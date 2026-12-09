from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_enable_organization_members_automated_discovery_configuration_request import (
    AutoEnableOrganizationMembersAutomatedDiscoveryConfigurationRequestOrStr,
)
from .enums.status_automated_discovery_configuration_request import StatusAutomatedDiscoveryConfigurationRequestOrStr


class AutomatedDiscoveryConfigurationRequest(SdkBaseModel):
    auto_enable_organization_members: Optional[
        AutoEnableOrganizationMembersAutomatedDiscoveryConfigurationRequestOrStr
    ] = Field(default=UNSET, alias="autoEnableOrganizationMembers")
    """Specifies whether to automatically enable automated sensitive data discovery for accounts in the organization.
    Valid values are: ALL (default), enable it for all existing accounts and new member accounts; NEW, enable it only
    for new member accounts; and, NONE, don't enable it for any accounts. If you specify NEW or NONE, automated
    sensitive data discovery continues to be enabled for any existing accounts that it's currently enabled for. To
    enable or disable it for individual member accounts, specify NEW or NONE, and then enable or disable it for each
    account by using the BatchUpdateAutomatedDi"""

    status: StatusAutomatedDiscoveryConfigurationRequestOrStr
    """The new status of automated sensitive data discovery for the organization or account. Valid values are: ENABLED,
    start or resume all automated sensitive data discovery activities; and, DISABLED, stop performing all automated
    sensitive data discovery activities. If you specify DISABLED for an administrator account, you also disable
    automated sensitive data discovery for all member accounts in the organization."""


class AutomatedDiscoveryConfigurationRequestDict(TypedDict):
    auto_enable_organization_members: NotRequired[
        AutoEnableOrganizationMembersAutomatedDiscoveryConfigurationRequestOrStr
    ]
    status: StatusAutomatedDiscoveryConfigurationRequestOrStr
