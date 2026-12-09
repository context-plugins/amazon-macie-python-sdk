from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .matching_bucket import MatchingBucket, MatchingBucketDict


class MatchingResource(SdkBaseModel):
    matching_bucket: Optional[MatchingBucket] = Field(default=UNSET, alias="matchingBucket")


class MatchingResourceDict(TypedDict):
    matching_bucket: NotRequired[MatchingBucketDict]
