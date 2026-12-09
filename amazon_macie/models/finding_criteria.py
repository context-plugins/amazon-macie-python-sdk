from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criterion_additional_properties import CriterionAdditionalProperties, CriterionAdditionalPropertiesDict


class FindingCriteria(SdkBaseModel):
    criterion: Optional[dict[str, CriterionAdditionalProperties]] = UNSET
    """A condition that specifies the property, operator, and one or more values to use to filter the results."""


class FindingCriteriaDict(TypedDict):
    criterion: NotRequired[dict[str, CriterionAdditionalPropertiesDict]]
