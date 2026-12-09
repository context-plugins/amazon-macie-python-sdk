from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The server-side encryption algorithm that's used by default to encrypt objects that are added to the bucket.
    Possible values are: AES256 - New objects use SSE-S3 encryption. They're encrypted with an Amazon S3 managed key.
    aws:kms - New objects use SSE-KMS encryption. They're encrypted with an KMS key (kmsMasterKeyId), either an Amazon
    Web Services managed key or a customer managed key. aws:kms:dsse - New objects use DSSE-KMS encryption. They're
    encrypted with an KMS key (kmsMasterKeyId), either an Amazon Web Services managed key or a customer managed key.
    NONE - The bucket's default encryptio"""

    NONE = "NONE"
    AES256 = "AES256"
    AWS_KMS = "aws:kms"
    AWS_KMS_DSSE = "aws:kms:dsse"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
