from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator_list_jobs_filter_term import ComparatorListJobsFilterTermOrStr
from .enums.key_list_jobs_filter_term import KeyListJobsFilterTermOrStr


class ListJobsFilterTerm(SdkBaseModel):
    comparator: Optional[ComparatorListJobsFilterTermOrStr] = UNSET
    """The operator to use to filter the results."""

    key: Optional[KeyListJobsFilterTermOrStr] = UNSET
    """The property to use to filter the results."""

    values: Optional[list[str]] = UNSET
    """An array that lists one or more values to use to filter the results."""


class ListJobsFilterTermDict(TypedDict):
    comparator: NotRequired[ComparatorListJobsFilterTermOrStr]
    key: NotRequired[KeyListJobsFilterTermOrStr]
    values: NotRequired[list[str]]
