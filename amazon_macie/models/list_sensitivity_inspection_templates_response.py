from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sensitivity_inspection_templates_entry import (
    SensitivityInspectionTemplatesEntry,
    SensitivityInspectionTemplatesEntryDict,
)


class ListSensitivityInspectionTemplatesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""

    sensitivity_inspection_templates: Optional[list[SensitivityInspectionTemplatesEntry]] = Field(
        default=UNSET, alias="sensitivityInspectionTemplates"
    )
    """An array that specifies the unique identifier and name of the sensitivity inspection template for the account."""


class ListSensitivityInspectionTemplatesResponseDict(TypedDict):
    next_token: NotRequired[str]
    sensitivity_inspection_templates: NotRequired[list[SensitivityInspectionTemplatesEntryDict]]
