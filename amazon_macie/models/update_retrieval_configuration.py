from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.retrieval_mode_update_retrieval_configuration import RetrievalModeUpdateRetrievalConfigurationOrStr


class UpdateRetrievalConfiguration(SdkBaseModel):
    retrieval_mode: RetrievalModeUpdateRetrievalConfigurationOrStr = Field(alias="retrievalMode")
    """The access method to use when retrieving sensitive data from affected S3 objects. Valid values are: ASSUME_ROLE,
    assume an IAM role that is in the affected Amazon Web Services account and delegates access to Amazon Macie; and,
    CALLER_CREDENTIALS, use the credentials of the IAM user who requests the sensitive data. If you specify ASSUME_ROLE,
    also specify the name of an existing IAM role for Macie to assume (roleName). If you change this value from
    ASSUME_ROLE to CALLER_CREDENTIALS for an existing configuration, Macie permanently deletes the external ID and role
    name currently specified for the"""

    role_name: Optional[str] = Field(default=UNSET, alias="roleName")
    """The name of the IAM role that is in the affected Amazon Web Services account and Amazon Macie is allowed to
    assume when retrieving sensitive data from affected S3 objects for the account. The trust and permissions policies
    for the role must meet all requirements for Macie to assume the role."""


class UpdateRetrievalConfigurationDict(TypedDict):
    retrieval_mode: RetrievalModeUpdateRetrievalConfigurationOrStr
    role_name: NotRequired[str]
