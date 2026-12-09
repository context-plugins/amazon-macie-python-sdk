from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_macie2_reveal_configuration_api import StatusAmazonMacie2RevealConfigurationApiOrStr


class RevealConfiguration(SdkBaseModel):
    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The Amazon Resource Name (ARN), ID, or alias of the KMS key to use to encrypt sensitive data that's retrieved.
    The key must be an existing, customer managed, symmetric encryption key that's enabled in the same Amazon Web
    Services Region as the Amazon Macie account. If this value specifies an alias, it must include the following prefix:
    alias/. If this value specifies a key that's owned by another Amazon Web Services account, it must specify the ARN
    of the key or the ARN of the key's alias."""

    status: StatusAmazonMacie2RevealConfigurationApiOrStr
    """The status of the configuration for the Amazon Macie account. In a response, possible values are: ENABLED, the
    configuration is currently enabled for the account; and, DISABLED, the configuration is currently disabled for the
    account. In a request, valid values are: ENABLED, enable the configuration for the account; and, DISABLED, disable
    the configuration for the account. If you disable the configuration, you also permanently delete current settings
    that specify how to access affected S3 objects. If your current access method is ASSUME_ROLE, Macie also deletes the
    external ID and role name cu"""


class RevealConfigurationDict(TypedDict):
    kms_key_id: NotRequired[str]
    status: StatusAmazonMacie2RevealConfigurationApiOrStr
