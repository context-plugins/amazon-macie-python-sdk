from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criteria_for_job import CriteriaForJob, CriteriaForJobDict


class CriteriaBlockForJob(SdkBaseModel):
    and_: Optional[list[CriteriaForJob]] = Field(default=UNSET, alias="and")
    """An array of conditions, one for each condition that determines which buckets to include or exclude from the job.
    If you specify more than one condition, Amazon Macie uses AND logic to join the conditions."""


class CriteriaBlockForJobDict(TypedDict):
    and_: NotRequired[list[CriteriaForJobDict]]
