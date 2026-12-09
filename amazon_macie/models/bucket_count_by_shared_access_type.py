from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketCountBySharedAccessType(SdkBaseModel):
    external: Optional[int] = UNSET
    """The total number of buckets that are shared with one or more of the following or any combination of the
    following: an Amazon CloudFront OAI, a CloudFront OAC, or an Amazon Web Services account that isn't in the same
    Amazon Macie organization."""

    internal: Optional[int] = UNSET
    """The total number of buckets that are shared with one or more Amazon Web Services accounts in the same Amazon
    Macie organization. These buckets aren't shared with Amazon CloudFront OAIs or OACs."""

    not_shared: Optional[int] = Field(default=UNSET, alias="notShared")
    """The total number of buckets that aren't shared with other Amazon Web Services accounts, Amazon CloudFront OAIs,
    or CloudFront OACs."""

    unknown: Optional[int] = UNSET
    """The total number of buckets that Amazon Macie wasn't able to evaluate shared access settings for. For example,
    the buckets' permissions settings or a quota prevented Macie from retrieving the requisite data. Macie can't
    determine whether the buckets are shared with other Amazon Web Services accounts, Amazon CloudFront OAIs, or
    CloudFront OACs."""


class BucketCountBySharedAccessTypeDict(TypedDict):
    external: NotRequired[int]
    internal: NotRequired[int]
    not_shared: NotRequired[int]
    unknown: NotRequired[int]
