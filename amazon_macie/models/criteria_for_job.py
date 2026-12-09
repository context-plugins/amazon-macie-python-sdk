from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .simple_criterion_for_job import SimpleCriterionForJob, SimpleCriterionForJobDict
from .tag_criterion_for_job import TagCriterionForJob, TagCriterionForJobDict


class CriteriaForJob(SdkBaseModel):
    simple_criterion: Optional[SimpleCriterionForJob] = Field(default=UNSET, alias="simpleCriterion")
    tag_criterion: Optional[TagCriterionForJob] = Field(default=UNSET, alias="tagCriterion")


class CriteriaForJobDict(TypedDict):
    simple_criterion: NotRequired[SimpleCriterionForJobDict]
    tag_criterion: NotRequired[TagCriterionForJobDict]
