from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_macie2_findings_api import StatusAmazonMacie2FindingsApiOrStr


class GetSensitiveDataOccurrencesResponse(SdkBaseModel):
    error: Optional[str] = UNSET
    """If an error occurred when Amazon Macie attempted to retrieve occurrences of sensitive data reported by the
    finding, a description of the error that occurred. This value is null if the status (status) of the request is
    PROCESSING or SUCCESS."""

    sensitive_data_occurrences: Optional[dict[str, Any]] = Field(default=UNSET, alias="sensitiveDataOccurrences")
    """A map that specifies 1-100 types of sensitive data reported by the finding and, for each type, 1-10 occurrences
    of sensitive data."""

    status: Optional[StatusAmazonMacie2FindingsApiOrStr] = UNSET
    """The status of the request to retrieve occurrences of sensitive data reported by the finding. Possible values are:
    ERROR - An error occurred when Amazon Macie attempted to locate, retrieve, or encrypt the sensitive data. The error
    value indicates the nature of the error that occurred. PROCESSING - Macie is processing the request. SUCCESS - Macie
    successfully located, retrieved, and encrypted the sensitive data."""


class GetSensitiveDataOccurrencesResponseDict(TypedDict):
    error: NotRequired[str]
    sensitive_data_occurrences: NotRequired[dict[str, Any]]
    status: NotRequired[StatusAmazonMacie2FindingsApiOrStr]
