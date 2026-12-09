from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.severity import SeverityOrStr


class SeverityLevel(SdkBaseModel):
    occurrences_threshold: int = Field(alias="occurrencesThreshold")
    """The minimum number of occurrences of text that must match the custom data identifier's detection criteria in
    order to produce a finding with the specified severity (severity)."""

    severity: SeverityOrStr
    """The severity to assign to a finding: if the number of occurrences is greater than or equal to the specified
    threshold (occurrencesThreshold); and, if applicable, the number of occurrences is less than the threshold for the
    next consecutive severity level for the custom data identifier, moving from LOW to HIGH."""


class SeverityLevelDict(TypedDict):
    occurrences_threshold: int
    severity: SeverityOrStr
