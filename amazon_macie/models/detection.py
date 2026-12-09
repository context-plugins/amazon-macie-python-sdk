from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_macie2_resource_profiles_api import TypeAmazonMacie2ResourceProfilesApiOrStr


class Detection(SdkBaseModel):
    arn: Optional[str] = UNSET
    """If the sensitive data was detected by a custom data identifier, the Amazon Resource Name (ARN) of the custom data
    identifier that detected the data. Otherwise, this value is null."""

    count: Optional[int] = UNSET
    """The total number of occurrences of the sensitive data."""

    id: Optional[str] = UNSET
    """The unique identifier for the custom data identifier or managed data identifier that detected the sensitive data.
    For additional details about a specified managed data identifier, see Using managed data identifiers in the Amazon
    Macie User Guide."""

    name: Optional[str] = UNSET
    """The name of the custom data identifier or managed data identifier that detected the sensitive data. For a managed
    data identifier, this value is the same as the unique identifier (id)."""

    suppressed: Optional[bool] = UNSET
    """Specifies whether occurrences of this type of sensitive data are excluded (true) or included (false) in the
    bucket's sensitivity score, if the score is calculated by Amazon Macie."""

    type_: Optional[TypeAmazonMacie2ResourceProfilesApiOrStr] = Field(default=UNSET, alias="type")
    """The type of data identifier that detected the sensitive data. Possible values are: CUSTOM, for a custom data
    identifier; and, MANAGED, for a managed data identifier."""


class DetectionDict(TypedDict):
    arn: NotRequired[str]
    count: NotRequired[int]
    id: NotRequired[str]
    name: NotRequired[str]
    suppressed: NotRequired[bool]
    type_: NotRequired[TypeAmazonMacie2ResourceProfilesApiOrStr]
