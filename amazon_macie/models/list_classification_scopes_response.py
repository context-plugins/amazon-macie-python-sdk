from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classification_scope_summary import ClassificationScopeSummary, ClassificationScopeSummaryDict


class ListClassificationScopesResponse(SdkBaseModel):
    classification_scopes: Optional[list[ClassificationScopeSummary]] = Field(
        default=UNSET, alias="classificationScopes"
    )
    """An array that specifies the unique identifier and name of the classification scope for the account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListClassificationScopesResponseDict(TypedDict):
    classification_scopes: NotRequired[list[ClassificationScopeSummaryDict]]
    next_token: NotRequired[str]
