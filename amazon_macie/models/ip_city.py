from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpCity(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the city."""


class IpCityDict(TypedDict):
    name: NotRequired[str]
