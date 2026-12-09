from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .criteria_block_for_job import CriteriaBlockForJob, CriteriaBlockForJobDict


class S3BucketCriteriaForJob(SdkBaseModel):
    excludes: Optional[CriteriaBlockForJob] = UNSET
    includes: Optional[CriteriaBlockForJob] = UNSET


class S3BucketCriteriaForJobDict(TypedDict):
    excludes: NotRequired[CriteriaBlockForJobDict]
    includes: NotRequired[CriteriaBlockForJobDict]
