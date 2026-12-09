from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedDataIdentifiersListRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken string that specifies which page of results to return in a paginated response."""


class ManagedDataIdentifiersListRequestDict(TypedDict):
    next_token: NotRequired[str]
