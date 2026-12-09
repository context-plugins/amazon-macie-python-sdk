from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_city import IpCity, IpCityDict
from .ip_country import IpCountry, IpCountryDict
from .ip_geo_location import IpGeoLocation, IpGeoLocationDict
from .ip_owner import IpOwner, IpOwnerDict


class IpAddressDetails(SdkBaseModel):
    ip_address_v4: Optional[str] = Field(default=UNSET, alias="ipAddressV4")
    """The Internet Protocol version 4 (IPv4) address of the device."""

    ip_city: Optional[IpCity] = Field(default=UNSET, alias="ipCity")
    ip_country: Optional[IpCountry] = Field(default=UNSET, alias="ipCountry")
    ip_geo_location: Optional[IpGeoLocation] = Field(default=UNSET, alias="ipGeoLocation")
    ip_owner: Optional[IpOwner] = Field(default=UNSET, alias="ipOwner")


class IpAddressDetailsDict(TypedDict):
    ip_address_v4: NotRequired[str]
    ip_city: NotRequired[IpCityDict]
    ip_country: NotRequired[IpCountryDict]
    ip_geo_location: NotRequired[IpGeoLocationDict]
    ip_owner: NotRequired[IpOwnerDict]
