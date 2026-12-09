from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.retrieval_mode import RetrievalModeOrStr


class RetrievalConfiguration(SdkBaseModel):
    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """The external ID to specify in the trust policy for the IAM role to assume when retrieving sensitive data from
    affected S3 objects (roleName). This value is null if the value for retrievalMode is CALLER_CREDENTIALS. This ID is
    a unique alphanumeric string that Amazon Macie generates automatically after you configure it to assume an IAM role.
    For a Macie administrator to retrieve sensitive data from an affected S3 object for a member account, the trust
    policy for the role in the member account must include an sts:ExternalId condition that requires this ID."""

    retrieval_mode: RetrievalModeOrStr = Field(alias="retrievalMode")
    """The access method that's used to retrieve sensitive data from affected S3 objects. Valid values are: ASSUME_ROLE,
    assume an IAM role that is in the affected Amazon Web Services account and delegates access to Amazon Macie
    (roleName); and, CALLER_CREDENTIALS, use the credentials of the IAM user who requests the sensitive data."""

    role_name: Optional[str] = Field(default=UNSET, alias="roleName")
    """The name of the IAM role that is in the affected Amazon Web Services account and Amazon Macie is allowed to
    assume when retrieving sensitive data from affected S3 objects for the account. This value is null if the value for
    retrievalMode is CALLER_CREDENTIALS."""


class RetrievalConfigurationDict(TypedDict):
    external_id: NotRequired[str]
    retrieval_mode: RetrievalModeOrStr
    role_name: NotRequired[str]
