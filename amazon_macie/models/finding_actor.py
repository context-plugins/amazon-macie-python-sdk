from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_details import DomainDetails, DomainDetailsDict
from .ip_address_details import IpAddressDetails, IpAddressDetailsDict
from .user_identity import UserIdentity, UserIdentityDict


class FindingActor(SdkBaseModel):
    domain_details: Optional[DomainDetails] = Field(default=UNSET, alias="domainDetails")
    ip_address_details: Optional[IpAddressDetails] = Field(default=UNSET, alias="ipAddressDetails")
    user_identity: Optional[UserIdentity] = Field(default=UNSET, alias="userIdentity")


class FindingActorDict(TypedDict):
    domain_details: NotRequired[DomainDetailsDict]
    ip_address_details: NotRequired[IpAddressDetailsDict]
    user_identity: NotRequired[UserIdentityDict]
