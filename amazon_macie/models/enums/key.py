from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Key(str, Enum):
    """The property to use in the condition."""

    ACCOUNT_ID = "ACCOUNT_ID"
    S3_BUCKET_NAME = "S3_BUCKET_NAME"
    S3_BUCKET_EFFECTIVE_PERMISSION = "S3_BUCKET_EFFECTIVE_PERMISSION"
    S3_BUCKET_SHARED_ACCESS = "S3_BUCKET_SHARED_ACCESS"
    AUTOMATED_DISCOVERY_MONITORING_STATUS = "AUTOMATED_DISCOVERY_MONITORING_STATUS"

    __str__ = str.__str__


KeyOrStr: TypeAlias = Annotated[Key | str, open_enum_validator(Key)]
