from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpGeoLocation(SdkBaseModel):
    lat: Optional[float] = UNSET
    """The latitude coordinate of the location, rounded to four decimal places."""

    lon: Optional[float] = UNSET
    """The longitude coordinate of the location, rounded to four decimal places."""


class IpGeoLocationDict(TypedDict):
    lat: NotRequired[float]
    lon: NotRequired[float]
