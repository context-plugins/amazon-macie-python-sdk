from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_count import GroupCount, GroupCountDict


class GetFindingStatisticsResponse(SdkBaseModel):
    counts_by_group: Optional[list[GroupCount]] = Field(default=UNSET, alias="countsByGroup")
    """An array of objects, one for each group of findings that matches the filter criteria specified in the request."""


class GetFindingStatisticsResponseDict(TypedDict):
    counts_by_group: NotRequired[list[GroupCountDict]]
