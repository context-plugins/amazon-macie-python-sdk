from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyAmazonMacie2JobsApi(str, Enum):
    """The property to use in the condition."""

    ACCOUNT_ID = "ACCOUNT_ID"
    S3_BUCKET_NAME = "S3_BUCKET_NAME"
    S3_BUCKET_EFFECTIVE_PERMISSION = "S3_BUCKET_EFFECTIVE_PERMISSION"
    S3_BUCKET_SHARED_ACCESS = "S3_BUCKET_SHARED_ACCESS"

    __str__ = str.__str__


KeyAmazonMacie2JobsApiOrStr: TypeAlias = Annotated[
    KeyAmazonMacie2JobsApi | str, open_enum_validator(KeyAmazonMacie2JobsApi)
]
