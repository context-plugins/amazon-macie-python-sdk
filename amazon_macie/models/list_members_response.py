from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member import Member, MemberDict


class ListMembersResponse(SdkBaseModel):
    members: Optional[list[Member]] = UNSET
    """An array of objects, one for each account that's associated with the administrator account and matches the
    criteria specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListMembersResponseDict(TypedDict):
    members: NotRequired[list[MemberDict]]
    next_token: NotRequired[str]
