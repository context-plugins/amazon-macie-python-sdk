from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClassificationScopeSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the classification scope."""

    name: Optional[str] = UNSET
    """The name of the classification scope: automated-sensitive-data-discovery."""


class ClassificationScopeSummaryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
