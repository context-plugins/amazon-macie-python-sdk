from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainDetails(SdkBaseModel):
    domain_name: Optional[str] = Field(default=UNSET, alias="domainName")
    """The name of the domain."""


class DomainDetailsDict(TypedDict):
    domain_name: NotRequired[str]
