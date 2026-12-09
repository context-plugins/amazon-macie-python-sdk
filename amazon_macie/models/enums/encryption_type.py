from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionType(str, Enum):
    """The server-side encryption algorithm that's used when storing data in the bucket or object. If default encryption
    settings aren't configured for the bucket or the object isn't encrypted using server-side encryption, this value is
    NONE."""

    NONE = "NONE"
    AES256 = "AES256"
    AWS_KMS = "aws:kms"
    UNKNOWN = "UNKNOWN"
    AWS_KMS_DSSE = "aws:kms:dsse"

    __str__ = str.__str__


EncryptionTypeOrStr: TypeAlias = Annotated[EncryptionType | str, open_enum_validator(EncryptionType)]
