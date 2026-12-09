from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .classification_details import ClassificationDetails, ClassificationDetailsDict
from .enums.category_finding import CategoryFindingOrStr
from .enums.type_finding import TypeFindingOrStr
from .policy_details import PolicyDetails, PolicyDetailsDict
from .resources_affected import ResourcesAffected, ResourcesAffectedDict
from .severity_amazon_macie2_findings_api import SeverityAmazonMacie2FindingsApi, SeverityAmazonMacie2FindingsApiDict


class Finding(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account that the finding applies to. This is typically the
    account that owns the affected resource."""

    archived: Optional[bool] = UNSET
    """Specifies whether the finding is archived (suppressed)."""

    category: Optional[CategoryFindingOrStr] = UNSET
    """The category of the finding. Possible values are: CLASSIFICATION, for a sensitive data finding; and, POLICY, for
    a policy finding."""

    classification_details: Optional[ClassificationDetails] = Field(default=UNSET, alias="classificationDetails")
    count: Optional[int] = UNSET
    """The total number of occurrences of the finding. For sensitive data findings, this value is always 1. All
    sensitive data findings are considered unique."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when Amazon Macie created the finding."""

    description: Optional[str] = UNSET
    """The description of the finding."""

    id: Optional[str] = UNSET
    """The unique identifier for the finding. This is a random string that Amazon Macie generates and assigns to a
    finding when it creates the finding."""

    partition: Optional[str] = UNSET
    """The Amazon Web Services partition that Amazon Macie created the finding in."""

    policy_details: Optional[PolicyDetails] = Field(default=UNSET, alias="policyDetails")
    region: Optional[str] = UNSET
    """The Amazon Web Services Region that Amazon Macie created the finding in."""

    resources_affected: Optional[ResourcesAffected] = Field(default=UNSET, alias="resourcesAffected")
    sample: Optional[bool] = UNSET
    """Specifies whether the finding is a sample finding. A sample finding is a finding that uses example data to
    demonstrate what a finding might contain."""

    schema_version: Optional[str] = Field(default=UNSET, alias="schemaVersion")
    """The version of the schema that was used to define the data structures in the finding."""

    severity: Optional[SeverityAmazonMacie2FindingsApi] = UNSET
    title: Optional[str] = UNSET
    """The brief description of the finding."""

    type_: Optional[TypeFindingOrStr] = Field(default=UNSET, alias="type")
    """The type of the finding."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in UTC and extended ISO 8601 format, when Amazon Macie last updated the finding. For sensitive
    data findings, this value is the same as the value for the createdAt property. All sensitive data findings are
    considered new."""


class FindingDict(TypedDict):
    account_id: NotRequired[str]
    archived: NotRequired[bool]
    category: NotRequired[CategoryFindingOrStr]
    classification_details: NotRequired[ClassificationDetailsDict]
    count: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    id: NotRequired[str]
    partition: NotRequired[str]
    policy_details: NotRequired[PolicyDetailsDict]
    region: NotRequired[str]
    resources_affected: NotRequired[ResourcesAffectedDict]
    sample: NotRequired[bool]
    schema_version: NotRequired[str]
    severity: NotRequired[SeverityAmazonMacie2FindingsApiDict]
    title: NotRequired[str]
    type_: NotRequired[TypeFindingOrStr]
    updated_at: NotRequired[RFC3339DateTime]
