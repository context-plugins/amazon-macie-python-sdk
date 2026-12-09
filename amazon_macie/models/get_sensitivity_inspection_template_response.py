from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sensitivity_inspection_template_excludes import (
    SensitivityInspectionTemplateExcludes,
    SensitivityInspectionTemplateExcludesDict,
)
from .sensitivity_inspection_template_includes import (
    SensitivityInspectionTemplateIncludes,
    SensitivityInspectionTemplateIncludesDict,
)


class GetSensitivityInspectionTemplateResponse(SdkBaseModel):
    description: Optional[str] = UNSET
    """The custom description of the template."""

    excludes: Optional[SensitivityInspectionTemplateExcludes] = UNSET
    includes: Optional[SensitivityInspectionTemplateIncludes] = UNSET
    name: Optional[str] = UNSET
    """The name of the template: automated-sensitive-data-discovery."""

    sensitivity_inspection_template_id: Optional[str] = Field(default=UNSET, alias="sensitivityInspectionTemplateId")
    """The unique identifier for the template."""


class GetSensitivityInspectionTemplateResponseDict(TypedDict):
    description: NotRequired[str]
    excludes: NotRequired[SensitivityInspectionTemplateExcludesDict]
    includes: NotRequired[SensitivityInspectionTemplateIncludesDict]
    name: NotRequired[str]
    sensitivity_inspection_template_id: NotRequired[str]
