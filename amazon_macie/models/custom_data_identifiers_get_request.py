from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomDataIdentifiersGetRequest(SdkBaseModel):
    ids: Optional[list[str]] = UNSET
    """An array of custom data identifier IDs, one for each custom data identifier to retrieve information about."""


class CustomDataIdentifiersGetRequestDict(TypedDict):
    ids: NotRequired[list[str]]
