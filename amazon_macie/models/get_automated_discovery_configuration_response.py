from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_enable_organization_members import AutoEnableOrganizationMembersOrStr
from .enums.status_get_automated_discovery_configuration_response import (
    StatusGetAutomatedDiscoveryConfigurationResponseOrStr,
)


class GetAutomatedDiscoveryConfigurationResponse(SdkBaseModel):
    auto_enable_organization_members: Optional[AutoEnableOrganizationMembersOrStr] = Field(
        default=UNSET, alias="autoEnableOrganizationMembers"
    )
    """Specifies whether automated sensitive data discovery is enabled automatically for accounts in the organization.
    Possible values are: ALL, enable it for all existing accounts and new member accounts; NEW, enable it only for new
    member accounts; and, NONE, don't enable it for any accounts."""

    classification_scope_id: Optional[str] = Field(default=UNSET, alias="classificationScopeId")
    """The unique identifier for the classification scope that's used when performing automated sensitive data
    discovery. The classification scope specifies S3 buckets to exclude from analyses."""

    disabled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="disabledAt")
    """The date and time, in UTC and extended ISO 8601 format, when automated sensitive data discovery was most recently
    disabled. This value is null if automated sensitive data discovery is currently enabled."""

    first_enabled_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstEnabledAt")
    """The date and time, in UTC and extended ISO 8601 format, when automated sensitive data discovery was initially
    enabled. This value is null if automated sensitive data discovery has never been enabled."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time, in UTC and extended ISO 8601 format, when the configuration settings or status of automated
    sensitive data discovery was most recently changed."""

    sensitivity_inspection_template_id: Optional[str] = Field(default=UNSET, alias="sensitivityInspectionTemplateId")
    """The unique identifier for the sensitivity inspection template that's used when performing automated sensitive
    data discovery. The template specifies which allow lists, custom data identifiers, and managed data identifiers to
    use when analyzing data."""

    status: Optional[StatusGetAutomatedDiscoveryConfigurationResponseOrStr] = UNSET
    """The current status of automated sensitive data discovery for the organization or account. Possible values are:
    ENABLED, use the specified settings to perform automated sensitive data discovery activities; and, DISABLED, don't
    perform automated sensitive data discovery activities."""


class GetAutomatedDiscoveryConfigurationResponseDict(TypedDict):
    auto_enable_organization_members: NotRequired[AutoEnableOrganizationMembersOrStr]
    classification_scope_id: NotRequired[str]
    disabled_at: NotRequired[RFC3339DateTime]
    first_enabled_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    sensitivity_inspection_template_id: NotRequired[str]
    status: NotRequired[StatusGetAutomatedDiscoveryConfigurationResponseOrStr]
