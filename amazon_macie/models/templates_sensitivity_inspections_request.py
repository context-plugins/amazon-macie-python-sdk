from __future__ import annotations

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


class TemplatesSensitivityInspectionsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A custom description of the template. The description can contain as many as 200 characters."""

    excludes: Optional[SensitivityInspectionTemplateExcludes] = UNSET
    includes: Optional[SensitivityInspectionTemplateIncludes] = UNSET


class TemplatesSensitivityInspectionsRequestDict(TypedDict):
    description: NotRequired[str]
    excludes: NotRequired[SensitivityInspectionTemplateExcludesDict]
    includes: NotRequired[SensitivityInspectionTemplateIncludesDict]
