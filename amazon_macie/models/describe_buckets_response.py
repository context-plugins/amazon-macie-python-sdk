from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket_metadata import BucketMetadata, BucketMetadataDict


class DescribeBucketsResponse(SdkBaseModel):
    buckets: Optional[list[BucketMetadata]] = UNSET
    """An array of objects, one for each bucket that matches the filter criteria specified in the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class DescribeBucketsResponseDict(TypedDict):
    buckets: NotRequired[list[BucketMetadataDict]]
    next_token: NotRequired[str]
