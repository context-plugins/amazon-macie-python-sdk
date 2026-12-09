from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class BucketServerSideEncryption(SdkBaseModel):
    kms_master_key_id: Optional[str] = Field(default=UNSET, alias="kmsMasterKeyId")
    """The Amazon Resource Name (ARN) or unique identifier (key ID) for the KMS key that's used by default to encrypt
    objects that are added to the bucket. This value is null if the bucket is configured to use an Amazon S3 managed key
    to encrypt new objects."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The server-side encryption algorithm that's used by default to encrypt objects that are added to the bucket.
    Possible values are: AES256 - New objects use SSE-S3 encryption. They're encrypted with an Amazon S3 managed key.
    aws:kms - New objects use SSE-KMS encryption. They're encrypted with an KMS key (kmsMasterKeyId), either an Amazon
    Web Services managed key or a customer managed key. aws:kms:dsse - New objects use DSSE-KMS encryption. They're
    encrypted with an KMS key (kmsMasterKeyId), either an Amazon Web Services managed key or a customer managed key.
    NONE - The bucket's default encryptio"""


class BucketServerSideEncryptionDict(TypedDict):
    kms_master_key_id: NotRequired[str]
    type_: NotRequired[TypeOrStr]
