from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator_amazon_macie2_jobs_api import ComparatorAmazonMacie2JobsApiOrStr
from .tag_criterion_pair_for_job import TagCriterionPairForJob, TagCriterionPairForJobDict


class TagCriterionForJob(SdkBaseModel):
    comparator: Optional[ComparatorAmazonMacie2JobsApiOrStr] = UNSET
    """The operator to use in the condition. Valid values are EQ (equals) and NE (not equals)."""

    tag_values: Optional[list[TagCriterionPairForJob]] = Field(default=UNSET, alias="tagValues")
    """The tag keys, tag values, or tag key and value pairs to use in the condition."""


class TagCriterionForJobDict(TypedDict):
    comparator: NotRequired[ComparatorAmazonMacie2JobsApiOrStr]
    tag_values: NotRequired[list[TagCriterionPairForJobDict]]
