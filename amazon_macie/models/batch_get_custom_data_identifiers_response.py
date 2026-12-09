from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_get_custom_data_identifier_summary import (
    BatchGetCustomDataIdentifierSummary,
    BatchGetCustomDataIdentifierSummaryDict,
)


class BatchGetCustomDataIdentifiersResponse(SdkBaseModel):
    custom_data_identifiers: Optional[list[BatchGetCustomDataIdentifierSummary]] = Field(
        default=UNSET, alias="customDataIdentifiers"
    )
    """An array of objects, one for each custom data identifier that matches the criteria specified in the request."""

    not_found_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="notFoundIdentifierIds")
    """An array of custom data identifier IDs, one for each custom data identifier that was specified in the request but
    doesn't correlate to an existing custom data identifier."""


class BatchGetCustomDataIdentifiersResponseDict(TypedDict):
    custom_data_identifiers: NotRequired[list[BatchGetCustomDataIdentifierSummaryDict]]
    not_found_identifier_ids: NotRequired[list[str]]
