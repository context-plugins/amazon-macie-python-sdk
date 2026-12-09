from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketCountByEffectivePermission(SdkBaseModel):
    publicly_accessible: Optional[int] = Field(default=UNSET, alias="publiclyAccessible")
    """The total number of buckets that allow the general public to have read or write access to the bucket."""

    publicly_readable: Optional[int] = Field(default=UNSET, alias="publiclyReadable")
    """The total number of buckets that allow the general public to have read access to the bucket."""

    publicly_writable: Optional[int] = Field(default=UNSET, alias="publiclyWritable")
    """The total number of buckets that allow the general public to have write access to the bucket."""

    unknown: Optional[int] = UNSET
    """The total number of buckets that Amazon Macie wasn't able to evaluate permissions settings for. For example, the
    buckets' policies or a quota prevented Macie from retrieving the requisite data. Macie can't determine whether the
    buckets are publicly accessible."""


class BucketCountByEffectivePermissionDict(TypedDict):
    publicly_accessible: NotRequired[int]
    publicly_readable: NotRequired[int]
    publicly_writable: NotRequired[int]
    unknown: NotRequired[int]
