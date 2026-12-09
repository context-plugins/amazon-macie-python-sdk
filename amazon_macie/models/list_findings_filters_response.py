from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .findings_filter_list_item import FindingsFilterListItem, FindingsFilterListItemDict


class ListFindingsFiltersResponse(SdkBaseModel):
    findings_filter_list_items: Optional[list[FindingsFilterListItem]] = Field(
        default=UNSET, alias="findingsFilterListItems"
    )
    """An array of objects, one for each filter that's associated with the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListFindingsFiltersResponseDict(TypedDict):
    findings_filter_list_items: NotRequired[list[FindingsFilterListItemDict]]
    next_token: NotRequired[str]
