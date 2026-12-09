from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Severity(str, Enum):
    """The severity to assign to a finding: if the number of occurrences is greater than or equal to the specified
    threshold (occurrencesThreshold); and, if applicable, the number of occurrences is less than the threshold for the
    next consecutive severity level for the custom data identifier, moving from LOW to HIGH."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


SeverityOrStr: TypeAlias = Annotated[Severity | str, open_enum_validator(Severity)]
