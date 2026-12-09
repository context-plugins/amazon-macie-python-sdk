from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_macie2_resource_profiles_api import TypeAmazonMacie2ResourceProfilesApiOrStr


class SuppressDataIdentifier(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the custom data identifier or managed data identifier that detected the type of
    sensitive data to exclude from the score."""

    type_: Optional[TypeAmazonMacie2ResourceProfilesApiOrStr] = Field(default=UNSET, alias="type")
    """The type of data identifier that detected the sensitive data. Possible values are: CUSTOM, for a custom data
    identifier; and, MANAGED, for a managed data identifier."""


class SuppressDataIdentifierDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[TypeAmazonMacie2ResourceProfilesApiOrStr]
