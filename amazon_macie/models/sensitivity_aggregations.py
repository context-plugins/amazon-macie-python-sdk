from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SensitivityAggregations(SdkBaseModel):
    classifiable_size_in_bytes: Optional[int] = Field(default=UNSET, alias="classifiableSizeInBytes")
    """The total storage size, in bytes, of all the objects that Amazon Macie can analyze in the buckets. These objects
    use a supported storage class and have a file name extension for a supported file or storage format. If versioning
    is enabled for any of the buckets, this value is based on the size of the latest version of each applicable object
    in the buckets. This value doesn't reflect the storage size of all versions of all applicable objects in the
    buckets."""

    publicly_accessible_count: Optional[int] = Field(default=UNSET, alias="publiclyAccessibleCount")
    """The total number of buckets that are publicly accessible due to a combination of permissions settings for each
    bucket."""

    total_count: Optional[int] = Field(default=UNSET, alias="totalCount")
    """The total number of buckets."""

    total_size_in_bytes: Optional[int] = Field(default=UNSET, alias="totalSizeInBytes")
    """The total storage size, in bytes, of the buckets. If versioning is enabled for any of the buckets, this value is
    based on the size of the latest version of each object in the buckets. This value doesn't reflect the storage size
    of all versions of the objects in the buckets."""


class SensitivityAggregationsDict(TypedDict):
    classifiable_size_in_bytes: NotRequired[int]
    publicly_accessible_count: NotRequired[int]
    total_count: NotRequired[int]
    total_size_in_bytes: NotRequired[int]
