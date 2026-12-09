from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListFindingsResponse(SdkBaseModel):
    finding_ids: Optional[list[str]] = Field(default=UNSET, alias="findingIds")
    """An array of strings, where each string is the unique identifier for a finding that matches the filter criteria
    specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListFindingsResponseDict(TypedDict):
    finding_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
