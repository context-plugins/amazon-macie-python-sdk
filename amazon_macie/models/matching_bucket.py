from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.automated_discovery_monitoring_status import AutomatedDiscoveryMonitoringStatusOrStr
from .enums.error_code_amazon_macie2_data_sources_api import ErrorCodeAmazonMacie2DataSourcesApiOrStr
from .job_details import JobDetails, JobDetailsDict
from .object_count_by_encryption_type import ObjectCountByEncryptionType, ObjectCountByEncryptionTypeDict
from .object_level_statistics import ObjectLevelStatistics, ObjectLevelStatisticsDict


class MatchingBucket(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account that owns the bucket."""

    automated_discovery_monitoring_status: Optional[AutomatedDiscoveryMonitoringStatusOrStr] = Field(
        default=UNSET, alias="automatedDiscoveryMonitoringStatus"
    )
    """Specifies whether automated sensitive data discovery is currently configured to analyze objects in the bucket.
    Possible values are: MONITORED, the bucket is included in analyses; and, NOT_MONITORED, the bucket is excluded from
    analyses. If automated sensitive data discovery is disabled for your account, this value is NOT_MONITORED."""

    bucket_name: Optional[str] = Field(default=UNSET, alias="bucketName")
    """The name of the bucket."""

    classifiable_object_count: Optional[int] = Field(default=UNSET, alias="classifiableObjectCount")
    """The total number of objects that Amazon Macie can analyze in the bucket. These objects use a supported storage
    class and have a file name extension for a supported file or storage format."""

    classifiable_size_in_bytes: Optional[int] = Field(default=UNSET, alias="classifiableSizeInBytes")
    """The total storage size, in bytes, of the objects that Amazon Macie can analyze in the bucket. These objects use a
    supported storage class and have a file name extension for a supported file or storage format. If versioning is
    enabled for the bucket, Macie calculates this value based on the size of the latest version of each applicable
    object in the bucket. This value doesn't reflect the storage size of all versions of each applicable object in the
    bucket."""

    error_code: Optional[ErrorCodeAmazonMacie2DataSourcesApiOrStr] = Field(default=UNSET, alias="errorCode")
    """The code for an error or issue that prevented Amazon Macie from retrieving and processing information about the
    bucket and the bucket's objects. Possible values are: ACCESS_DENIED - Macie doesn't have permission to retrieve the
    information. For example, the bucket has a restrictive bucket policy and Amazon S3 denied the request.
    BUCKET_COUNT_EXCEEDS_QUOTA - Retrieving and processing the information would exceed the quota for the number of
    buckets that Macie monitors for an account (10,000). If this value is null, Macie was able to retrieve and process
    the information."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A brief description of the error or issue (errorCode) that prevented Amazon Macie from retrieving and processing
    information about the bucket and the bucket's objects. This value is null if Macie was able to retrieve and process
    the information."""

    job_details: Optional[JobDetails] = Field(default=UNSET, alias="jobDetails")
    last_automated_discovery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAutomatedDiscoveryTime")
    """The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently analyzed objects in the
    bucket while performing automated sensitive data discovery. This value is null if this analysis hasn't occurred."""

    object_count: Optional[int] = Field(default=UNSET, alias="objectCount")
    """The total number of objects in the bucket."""

    object_count_by_encryption_type: Optional[ObjectCountByEncryptionType] = Field(
        default=UNSET, alias="objectCountByEncryptionType"
    )
    sensitivity_score: Optional[int] = Field(default=UNSET, alias="sensitivityScore")
    """The sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive).If automated
    sensitive data discovery has never been enabled for your account or it's been disabled for your organization or
    standalone account for more than 30 days, possible values are: 1, the bucket is empty; or, 50, the bucket stores
    objects but it's been excluded from recent analyses."""

    size_in_bytes: Optional[int] = Field(default=UNSET, alias="sizeInBytes")
    """The total storage size, in bytes, of the bucket. If versioning is enabled for the bucket, Amazon Macie calculates
    this value based on the size of the latest version of each object in the bucket. This value doesn't reflect the
    storage size of all versions of each object in the bucket."""

    size_in_bytes_compressed: Optional[int] = Field(default=UNSET, alias="sizeInBytesCompressed")
    """The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the bucket. If
    versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of
    each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable
    object in the bucket."""

    unclassifiable_object_count: Optional[ObjectLevelStatistics] = Field(
        default=UNSET, alias="unclassifiableObjectCount"
    )
    unclassifiable_object_size_in_bytes: Optional[ObjectLevelStatistics] = Field(
        default=UNSET, alias="unclassifiableObjectSizeInBytes"
    )


class MatchingBucketDict(TypedDict):
    account_id: NotRequired[str]
    automated_discovery_monitoring_status: NotRequired[AutomatedDiscoveryMonitoringStatusOrStr]
    bucket_name: NotRequired[str]
    classifiable_object_count: NotRequired[int]
    classifiable_size_in_bytes: NotRequired[int]
    error_code: NotRequired[ErrorCodeAmazonMacie2DataSourcesApiOrStr]
    error_message: NotRequired[str]
    job_details: NotRequired[JobDetailsDict]
    last_automated_discovery_time: NotRequired[RFC3339DateTime]
    object_count: NotRequired[int]
    object_count_by_encryption_type: NotRequired[ObjectCountByEncryptionTypeDict]
    sensitivity_score: NotRequired[int]
    size_in_bytes: NotRequired[int]
    size_in_bytes_compressed: NotRequired[int]
    unclassifiable_object_count: NotRequired[ObjectLevelStatisticsDict]
    unclassifiable_object_size_in_bytes: NotRequired[ObjectLevelStatisticsDict]
