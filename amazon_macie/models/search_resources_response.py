from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matching_resource import MatchingResource, MatchingResourceDict


class SearchResourcesResponse(SdkBaseModel):
    matching_resources: Optional[list[MatchingResource]] = Field(default=UNSET, alias="matchingResources")
    """An array of objects, one for each resource that matches the filter criteria specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class SearchResourcesResponseDict(TypedDict):
    matching_resources: NotRequired[list[MatchingResourceDict]]
    next_token: NotRequired[str]
