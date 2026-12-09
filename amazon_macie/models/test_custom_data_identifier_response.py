from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TestCustomDataIdentifierResponse(SdkBaseModel):
    match_count: Optional[int] = Field(default=UNSET, alias="matchCount")
    """The number of occurrences of sample text that matched the criteria specified by the custom data identifier."""


class TestCustomDataIdentifierResponseDict(TypedDict):
    match_count: NotRequired[int]
