from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_get_findings_filter_response import ActionGetFindingsFilterResponseOrStr
from .finding_criteria import FindingCriteria, FindingCriteriaDict


class GetFindingsFilterResponse(SdkBaseModel):
    action: Optional[ActionGetFindingsFilterResponseOrStr] = UNSET
    """The action that's performed on findings that match the filter criteria (findingCriteria). Possible values are:
    ARCHIVE, suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the filter."""

    description: Optional[str] = UNSET
    """The custom description of the filter."""

    finding_criteria: Optional[FindingCriteria] = Field(default=UNSET, alias="findingCriteria")
    id: Optional[str] = UNSET
    """The unique identifier for the filter."""

    name: Optional[str] = UNSET
    """The custom name of the filter."""

    position: Optional[int] = UNSET
    """The position of the filter in the list of saved filters on the Amazon Macie console. This value also determines
    the order in which the filter is applied to findings, relative to other filters that are also applied to the
    findings."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies which tags (keys and values) are associated with the filter."""


class GetFindingsFilterResponseDict(TypedDict):
    action: NotRequired[ActionGetFindingsFilterResponseOrStr]
    arn: NotRequired[str]
    description: NotRequired[str]
    finding_criteria: NotRequired[FindingCriteriaDict]
    id: NotRequired[str]
    name: NotRequired[str]
    position: NotRequired[int]
    tags: NotRequired[dict[str, str]]
