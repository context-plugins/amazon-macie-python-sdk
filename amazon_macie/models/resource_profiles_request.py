from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceProfilesRequest(SdkBaseModel):
    sensitivity_score_override: Optional[int] = Field(default=UNSET, alias="sensitivityScoreOverride")
    """The new sensitivity score for the bucket. Valid values are: 100, assign the maximum score and apply the Sensitive
    label to the bucket; and, null (empty), assign a score that Amazon Macie calculates automatically after you submit
    the request."""


class ResourceProfilesRequestDict(TypedDict):
    sensitivity_score_override: NotRequired[int]
