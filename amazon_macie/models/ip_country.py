from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpCountry(SdkBaseModel):
    code: Optional[str] = UNSET
    """The two-character code, in ISO 3166-1 alpha-2 format, for the country that the IP address originated from. For
    example, US for the United States."""

    name: Optional[str] = UNSET
    """The name of the country that the IP address originated from."""


class IpCountryDict(TypedDict):
    code: NotRequired[str]
    name: NotRequired[str]
