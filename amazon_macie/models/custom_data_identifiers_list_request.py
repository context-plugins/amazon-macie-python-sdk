from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomDataIdentifiersListRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of items to include in each page of the response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string that specifies which page of results to return in a paginated response."""


class CustomDataIdentifiersListRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
