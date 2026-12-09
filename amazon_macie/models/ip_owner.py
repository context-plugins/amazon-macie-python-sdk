from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpOwner(SdkBaseModel):
    asn: Optional[str] = UNSET
    """The autonomous system number (ASN) for the autonomous system that included the IP address."""

    asn_org: Optional[str] = Field(default=UNSET, alias="asnOrg")
    """The organization identifier that's associated with the autonomous system number (ASN) for the autonomous system
    that included the IP address."""

    isp: Optional[str] = UNSET
    """The name of the internet service provider (ISP) that owned the IP address."""

    org: Optional[str] = UNSET
    """The name of the organization that owned the IP address."""


class IpOwnerDict(TypedDict):
    asn: NotRequired[str]
    asn_org: NotRequired[str]
    isp: NotRequired[str]
    org: NotRequired[str]
