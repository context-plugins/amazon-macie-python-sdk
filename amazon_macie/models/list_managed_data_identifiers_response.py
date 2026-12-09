from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_data_identifier_summary import ManagedDataIdentifierSummary, ManagedDataIdentifierSummaryDict


class ListManagedDataIdentifiersResponse(SdkBaseModel):
    items: Optional[list[ManagedDataIdentifierSummary]] = UNSET
    """An array of objects, one for each managed data identifier."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListManagedDataIdentifiersResponseDict(TypedDict):
    items: NotRequired[list[ManagedDataIdentifierSummaryDict]]
    next_token: NotRequired[str]
