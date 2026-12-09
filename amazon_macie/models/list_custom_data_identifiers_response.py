from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_data_identifier_summary import CustomDataIdentifierSummary, CustomDataIdentifierSummaryDict


class ListCustomDataIdentifiersResponse(SdkBaseModel):
    items: Optional[list[CustomDataIdentifierSummary]] = UNSET
    """An array of objects, one for each custom data identifier."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListCustomDataIdentifiersResponseDict(TypedDict):
    items: NotRequired[list[CustomDataIdentifierSummaryDict]]
    next_token: NotRequired[str]
