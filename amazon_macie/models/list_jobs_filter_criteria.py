from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_jobs_filter_term import ListJobsFilterTerm, ListJobsFilterTermDict


class ListJobsFilterCriteria(SdkBaseModel):
    excludes: Optional[list[ListJobsFilterTerm]] = UNSET
    """An array of objects, one for each condition that determines which jobs to exclude from the results."""

    includes: Optional[list[ListJobsFilterTerm]] = UNSET
    """An array of objects, one for each condition that determines which jobs to include in the results."""


class ListJobsFilterCriteriaDict(TypedDict):
    excludes: NotRequired[list[ListJobsFilterTermDict]]
    includes: NotRequired[list[ListJobsFilterTermDict]]
