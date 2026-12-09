from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeName(str, Enum):
    """The property to sort the results by."""

    ACCOUNT_ID = "ACCOUNT_ID"
    RESOURCE_NAME = "RESOURCE_NAME"
    S3_CLASSIFIABLE_OBJECT_COUNT = "S3_CLASSIFIABLE_OBJECT_COUNT"
    S3_CLASSIFIABLE_SIZE_IN_BYTES = "S3_CLASSIFIABLE_SIZE_IN_BYTES"

    __str__ = str.__str__


AttributeNameOrStr: TypeAlias = Annotated[AttributeName | str, open_enum_validator(AttributeName)]
