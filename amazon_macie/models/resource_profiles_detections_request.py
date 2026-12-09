from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .suppress_data_identifier import SuppressDataIdentifier, SuppressDataIdentifierDict


class ResourceProfilesDetectionsRequest(SdkBaseModel):
    suppress_data_identifiers: Optional[list[SuppressDataIdentifier]] = Field(
        default=UNSET, alias="suppressDataIdentifiers"
    )
    """An array of objects, one for each custom data identifier or managed data identifier that detected a type of
    sensitive data to exclude from the bucket's score. To include all sensitive data types in the score, don't specify
    any values for this array."""


class ResourceProfilesDetectionsRequestDict(TypedDict):
    suppress_data_identifiers: NotRequired[list[SuppressDataIdentifierDict]]
