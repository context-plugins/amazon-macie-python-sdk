from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.finding_type import FindingTypeOrStr


class FindingsSampleRequest(SdkBaseModel):
    finding_types: Optional[list[FindingTypeOrStr]] = Field(default=UNSET, alias="findingTypes")
    """An array of finding types, one for each type of sample finding to create. To create a sample of every type of
    finding that Amazon Macie supports, don't include this array in your request."""


class FindingsSampleRequestDict(TypedDict):
    finding_types: NotRequired[list[FindingTypeOrStr]]
