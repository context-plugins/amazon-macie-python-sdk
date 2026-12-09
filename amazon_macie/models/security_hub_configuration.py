from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SecurityHubConfiguration(SdkBaseModel):
    publish_classification_findings: bool = Field(alias="publishClassificationFindings")
    """Specifies whether to publish sensitive data findings to Security Hub. If you set this value to true, Amazon Macie
    automatically publishes all sensitive data findings that weren't suppressed by a findings filter. The default value
    is false."""

    publish_policy_findings: bool = Field(alias="publishPolicyFindings")
    """Specifies whether to publish policy findings to Security Hub. If you set this value to true, Amazon Macie
    automatically publishes all new and updated policy findings that weren't suppressed by a findings filter. The
    default value is true."""


class SecurityHubConfigurationDict(TypedDict):
    publish_classification_findings: bool
    publish_policy_findings: bool
