from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SensitivityInspectionTemplatesEntry(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the sensitivity inspection template."""

    name: Optional[str] = UNSET
    """The name of the sensitivity inspection template: automated-sensitive-data-discovery."""


class SensitivityInspectionTemplatesEntryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
