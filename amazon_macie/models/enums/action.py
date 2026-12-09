from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The action that's performed on findings that match the filter criteria. Possible values are: ARCHIVE, suppress
    (automatically archive) the findings; and, NOOP, don't perform any action on the findings."""

    ARCHIVE = "ARCHIVE"
    NOOP = "NOOP"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
