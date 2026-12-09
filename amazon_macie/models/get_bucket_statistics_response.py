from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bucket_count_by_effective_permission import BucketCountByEffectivePermission, BucketCountByEffectivePermissionDict
from .bucket_count_by_encryption_type import BucketCountByEncryptionType, BucketCountByEncryptionTypeDict
from .bucket_count_by_shared_access_type import BucketCountBySharedAccessType, BucketCountBySharedAccessTypeDict
from .bucket_count_policy_allows_unencrypted_object_uploads import (
    BucketCountPolicyAllowsUnencryptedObjectUploads,
    BucketCountPolicyAllowsUnencryptedObjectUploadsDict,
)
from .bucket_statistics_by_sensitivity import BucketStatisticsBySensitivity, BucketStatisticsBySensitivityDict
from .object_level_statistics import ObjectLevelStatistics, ObjectLevelStatisticsDict


class GetBucketStatisticsResponse(SdkBaseModel):
    bucket_count: Optional[int] = Field(default=UNSET, alias="bucketCount")
    """The total number of buckets."""

    bucket_count_by_effective_permission: Optional[BucketCountByEffectivePermission] = Field(
        default=UNSET, alias="bucketCountByEffectivePermission"
    )
    bucket_count_by_encryption_type: Optional[BucketCountByEncryptionType] = Field(
        default=UNSET, alias="bucketCountByEncryptionType"
    )
    bucket_count_by_object_encryption_requirement: Optional[BucketCountPolicyAllowsUnencryptedObjectUploads] = Field(
        default=UNSET, alias="bucketCountByObjectEncryptionRequirement"
    )
    bucket_count_by_shared_access_type: Optional[BucketCountBySharedAccessType] = Field(
        default=UNSET, alias="bucketCountBySharedAccessType"
    )
    bucket_statistics_by_sensitivity: Optional[BucketStatisticsBySensitivity] = Field(
        default=UNSET, alias="bucketStatisticsBySensitivity"
    )
    classifiable_object_count: Optional[int] = Field(default=UNSET, alias="classifiableObjectCount")
    """The total number of objects that Amazon Macie can analyze in the buckets. These objects use a supported storage
    class and have a file name extension for a supported file or storage format."""

    classifiable_size_in_bytes: Optional[int] = Field(default=UNSET, alias="classifiableSizeInBytes")
    """The total storage size, in bytes, of all the objects that Amazon Macie can analyze in the buckets. These objects
    use a supported storage class and have a file name extension for a supported file or storage format. If versioning
    is enabled for any of the buckets, this value is based on the size of the latest version of each applicable object
    in the buckets. This value doesn't reflect the storage size of all versions of all applicable objects in the
    buckets."""

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently retrieved bucket or
    object metadata from Amazon S3 for the buckets."""

    object_count: Optional[int] = Field(default=UNSET, alias="objectCount")
    """The total number of objects in the buckets."""

    size_in_bytes: Optional[int] = Field(default=UNSET, alias="sizeInBytes")
    """The total storage size, in bytes, of the buckets. If versioning is enabled for any of the buckets, this value is
    based on the size of the latest version of each object in the buckets. This value doesn't reflect the storage size
    of all versions of the objects in the buckets."""

    size_in_bytes_compressed: Optional[int] = Field(default=UNSET, alias="sizeInBytesCompressed")
    """The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the buckets. If
    versioning is enabled for any of the buckets, this value is based on the size of the latest version of each
    applicable object in the buckets. This value doesn't reflect the storage size of all versions of the applicable
    objects in the buckets."""

    unclassifiable_object_count: Optional[ObjectLevelStatistics] = Field(
        default=UNSET, alias="unclassifiableObjectCount"
    )
    unclassifiable_object_size_in_bytes: Optional[ObjectLevelStatistics] = Field(
        default=UNSET, alias="unclassifiableObjectSizeInBytes"
    )


class GetBucketStatisticsResponseDict(TypedDict):
    bucket_count: NotRequired[int]
    bucket_count_by_effective_permission: NotRequired[BucketCountByEffectivePermissionDict]
    bucket_count_by_encryption_type: NotRequired[BucketCountByEncryptionTypeDict]
    bucket_count_by_object_encryption_requirement: NotRequired[BucketCountPolicyAllowsUnencryptedObjectUploadsDict]
    bucket_count_by_shared_access_type: NotRequired[BucketCountBySharedAccessTypeDict]
    bucket_statistics_by_sensitivity: NotRequired[BucketStatisticsBySensitivityDict]
    classifiable_object_count: NotRequired[int]
    classifiable_size_in_bytes: NotRequired[int]
    last_updated: NotRequired[RFC3339DateTime]
    object_count: NotRequired[int]
    size_in_bytes: NotRequired[int]
    size_in_bytes_compressed: NotRequired[int]
    unclassifiable_object_count: NotRequired[ObjectLevelStatisticsDict]
    unclassifiable_object_size_in_bytes: NotRequired[ObjectLevelStatisticsDict]
