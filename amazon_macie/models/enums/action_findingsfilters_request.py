from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionFindingsfiltersRequest(str, Enum):
    """The action to perform on findings that match the filter criteria (findingCriteria). Valid values are: ARCHIVE,
    suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings."""

    ARCHIVE = "ARCHIVE"
    NOOP = "NOOP"

    __str__ = str.__str__


ActionFindingsfiltersRequestOrStr: TypeAlias = Annotated[
    ActionFindingsfiltersRequest | str, open_enum_validator(ActionFindingsfiltersRequest)
]
