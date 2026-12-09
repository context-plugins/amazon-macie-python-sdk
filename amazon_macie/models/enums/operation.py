from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Operation(str, Enum):
    """Specifies how to apply the changes to the exclusion list. Valid values are: ADD - Append the specified bucket
    names to the current list. REMOVE - Remove the specified bucket names from the current list. REPLACE - Overwrite the
    current list with the specified list of bucket names. If you specify this value, Amazon Macie removes all existing
    names from the list and adds all the specified names to the list."""

    ADD = "ADD"
    REPLACE = "REPLACE"
    REMOVE = "REMOVE"

    __str__ = str.__str__


OperationOrStr: TypeAlias = Annotated[Operation | str, open_enum_validator(Operation)]
