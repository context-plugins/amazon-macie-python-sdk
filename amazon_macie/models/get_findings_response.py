from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding import Finding, FindingDict


class GetFindingsResponse(SdkBaseModel):
    findings: Optional[list[Finding]] = UNSET
    """An array of objects, one for each finding that matches the criteria specified in the request."""


class GetFindingsResponseDict(TypedDict):
    findings: NotRequired[list[FindingDict]]
