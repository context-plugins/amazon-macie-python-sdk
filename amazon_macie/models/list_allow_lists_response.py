from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allow_list_summary import AllowListSummary, AllowListSummaryDict


class ListAllowListsResponse(SdkBaseModel):
    allow_lists: Optional[list[AllowListSummary]] = Field(default=UNSET, alias="allowLists")
    """An array of objects, one for each allow list."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListAllowListsResponseDict(TypedDict):
    allow_lists: NotRequired[list[AllowListSummaryDict]]
    next_token: NotRequired[str]
