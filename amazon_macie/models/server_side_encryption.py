from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_type import EncryptionTypeOrStr


class ServerSideEncryption(SdkBaseModel):
    encryption_type: Optional[EncryptionTypeOrStr] = Field(default=UNSET, alias="encryptionType")
    """The server-side encryption algorithm that's used when storing data in the bucket or object. If default encryption
    settings aren't configured for the bucket or the object isn't encrypted using server-side encryption, this value is
    NONE."""

    kms_master_key_id: Optional[str] = Field(default=UNSET, alias="kmsMasterKeyId")
    """The Amazon Resource Name (ARN) or unique identifier (key ID) for the KMS key that's used to encrypt data in the
    bucket or the object. This value is null if an KMS key isn't used to encrypt the data."""


class ServerSideEncryptionDict(TypedDict):
    encryption_type: NotRequired[EncryptionTypeOrStr]
    kms_master_key_id: NotRequired[str]
