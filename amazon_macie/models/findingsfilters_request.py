from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_findingsfilters_request import ActionFindingsfiltersRequestOrStr
from .finding_criteria import FindingCriteria, FindingCriteriaDict


class FindingsfiltersRequest(SdkBaseModel):
    action: ActionFindingsfiltersRequestOrStr
    """The action to perform on findings that match the filter criteria (findingCriteria). Valid values are: ARCHIVE,
    suppress (automatically archive) the findings; and, NOOP, don't perform any action on the findings."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive token that you provide to ensure the idempotency of the request."""

    description: Optional[str] = UNSET
    """A custom description of the filter. The description can contain as many as 512 characters. We strongly recommend
    that you avoid including any sensitive data in the description of a filter. Other users of your account might be
    able to see this description, depending on the actions that they're allowed to perform in Amazon Macie."""

    finding_criteria: FindingCriteria = Field(alias="findingCriteria")
    name: str
    """A custom name for the filter. The name must contain at least 3 characters and can contain as many as 64
    characters. We strongly recommend that you avoid including any sensitive data in the name of a filter. Other users
    of your account might be able to see this name, depending on the actions that they're allowed to perform in Amazon
    Macie."""

    position: Optional[int] = UNSET
    """The position of the filter in the list of saved filters on the Amazon Macie console. This value also determines
    the order in which the filter is applied to findings, relative to other filters that are also applied to the
    findings."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies the tags to associate with the filter. A findings filter can have a
    maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is
    128 characters. The maximum length of a tag value is 256 characters."""


class FindingsfiltersRequestDict(TypedDict):
    action: ActionFindingsfiltersRequestOrStr
    client_token: NotRequired[str]
    description: NotRequired[str]
    finding_criteria: FindingCriteriaDict
    name: str
    position: NotRequired[int]
    tags: NotRequired[dict[str, str]]
