from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_scoping_block import JobScopingBlock, JobScopingBlockDict


class Scoping(SdkBaseModel):
    excludes: Optional[JobScopingBlock] = UNSET
    includes: Optional[JobScopingBlock] = UNSET


class ScopingDict(TypedDict):
    excludes: NotRequired[JobScopingBlockDict]
    includes: NotRequired[JobScopingBlockDict]
