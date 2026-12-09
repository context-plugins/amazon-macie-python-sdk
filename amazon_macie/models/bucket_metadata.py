from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bucket_public_access import BucketPublicAccess, BucketPublicAccessDict
from .bucket_server_side_encryption import BucketServerSideEncryption, BucketServerSideEncryptionDict
from .enums.allows_unencrypted_object_uploads import AllowsUnencryptedObjectUploadsOrStr
from .enums.automated_discovery_monitoring_status import AutomatedDiscoveryMonitoringStatusOrStr
from .enums.error_code_amazon_macie2_data_sources_api import ErrorCodeAmazonMacie2DataSourcesApiOrStr
from .enums.shared_access import SharedAccessOrStr
from .job_details import JobDetails, JobDetailsDict
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .object_count_by_encryption_type import ObjectCountByEncryptionType, ObjectCountByEncryptionTypeDict
from .object_level_statistics import ObjectLevelStatistics, ObjectLevelStatisticsDict
from .replication_details import ReplicationDetails, ReplicationDetailsDict


class BucketMetadata(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account that owns the bucket."""

    allows_unencrypted_object_uploads: Optional[AllowsUnencryptedObjectUploadsOrStr] = Field(
        default=UNSET, alias="allowsUnencryptedObjectUploads"
    )
    """Specifies whether the bucket policy for the bucket requires server-side encryption of objects when objects are
    added to the bucket. Possible values are: FALSE - The bucket policy requires server-side encryption of new objects.
    PutObject requests must include a valid server-side encryption header. TRUE - The bucket doesn't have a bucket
    policy or it has a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy
    exists, it doesn't require PutObject requests to include a valid server-side encryption header. UNKNOWN - Amazon
    Macie can't determine whether the buc"""

    automated_discovery_monitoring_status: Optional[AutomatedDiscoveryMonitoringStatusOrStr] = Field(
        default=UNSET, alias="automatedDiscoveryMonitoringStatus"
    )
    """Specifies whether automated sensitive data discovery is currently configured to analyze objects in the bucket.
    Possible values are: MONITORED, the bucket is included in analyses; and, NOT_MONITORED, the bucket is excluded from
    analyses. If automated sensitive data discovery is disabled for your account, this value is NOT_MONITORED."""

    bucket_arn: Optional[str] = Field(default=UNSET, alias="bucketArn")
    """The Amazon Resource Name (ARN) of the bucket."""

    bucket_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="bucketCreatedAt")
    """The date and time, in UTC and extended ISO 8601 format, when the bucket was created. This value can also indicate
    when changes such as edits to the bucket's policy were most recently made to the bucket."""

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

    last_updated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdated")
    """The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently retrieved bucket or
    object metadata from Amazon S3 for the bucket."""

    object_count: Optional[int] = Field(default=UNSET, alias="objectCount")
    """The total number of objects in the bucket."""

    object_count_by_encryption_type: Optional[ObjectCountByEncryptionType] = Field(
        default=UNSET, alias="objectCountByEncryptionType"
    )
    public_access: Optional[BucketPublicAccess] = Field(default=UNSET, alias="publicAccess")
    region: Optional[str] = UNSET
    """The Amazon Web Services Region that hosts the bucket."""

    replication_details: Optional[ReplicationDetails] = Field(default=UNSET, alias="replicationDetails")
    sensitivity_score: Optional[int] = Field(default=UNSET, alias="sensitivityScore")
    """The sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive).If automated
    sensitive data discovery has never been enabled for your account or it's been disabled for your organization or
    standalone account for more than 30 days, possible values are: 1, the bucket is empty; or, 50, the bucket stores
    objects but it's been excluded from recent analyses."""

    server_side_encryption: Optional[BucketServerSideEncryption] = Field(default=UNSET, alias="serverSideEncryption")
    shared_access: Optional[SharedAccessOrStr] = Field(default=UNSET, alias="sharedAccess")
    """Specifies whether the bucket is shared with another Amazon Web Services account, an Amazon CloudFront origin
    access identity (OAI), or a CloudFront origin access control (OAC). Possible values are: EXTERNAL - The bucket is
    shared with one or more of the following or any combination of the following: a CloudFront OAI, a CloudFront OAC, or
    an Amazon Web Services account that isn't part of your Amazon Macie organization. INTERNAL - The bucket is shared
    with one or more Amazon Web Services accounts that are part of your Amazon Macie organization. It isn't shared with
    a CloudFront OAI or OAC. NOT_S"""

    size_in_bytes: Optional[int] = Field(default=UNSET, alias="sizeInBytes")
    """The total storage size, in bytes, of the bucket. If versioning is enabled for the bucket, Amazon Macie calculates
    this value based on the size of the latest version of each object in the bucket. This value doesn't reflect the
    storage size of all versions of each object in the bucket."""

    size_in_bytes_compressed: Optional[int] = Field(default=UNSET, alias="sizeInBytesCompressed")
    """The total storage size, in bytes, of the objects that are compressed (.gz, .gzip, .zip) files in the bucket. If
    versioning is enabled for the bucket, Amazon Macie calculates this value based on the size of the latest version of
    each applicable object in the bucket. This value doesn't reflect the storage size of all versions of each applicable
    object in the bucket."""

    tags: Optional[list[KeyValuePair]] = UNSET
    """An array that specifies the tags (keys and values) that are associated with the bucket."""

    unclassifiable_object_count: Optional[ObjectLevelStatistics] = Field(
        default=UNSET, alias="unclassifiableObjectCount"
    )
    unclassifiable_object_size_in_bytes: Optional[ObjectLevelStatistics] = Field(
        default=UNSET, alias="unclassifiableObjectSizeInBytes"
    )
    versioning: Optional[bool] = UNSET
    """Specifies whether versioning is enabled for the bucket."""


class BucketMetadataDict(TypedDict):
    account_id: NotRequired[str]
    allows_unencrypted_object_uploads: NotRequired[AllowsUnencryptedObjectUploadsOrStr]
    automated_discovery_monitoring_status: NotRequired[AutomatedDiscoveryMonitoringStatusOrStr]
    bucket_arn: NotRequired[str]
    bucket_created_at: NotRequired[RFC3339DateTime]
    bucket_name: NotRequired[str]
    classifiable_object_count: NotRequired[int]
    classifiable_size_in_bytes: NotRequired[int]
    error_code: NotRequired[ErrorCodeAmazonMacie2DataSourcesApiOrStr]
    error_message: NotRequired[str]
    job_details: NotRequired[JobDetailsDict]
    last_automated_discovery_time: NotRequired[RFC3339DateTime]
    last_updated: NotRequired[RFC3339DateTime]
    object_count: NotRequired[int]
    object_count_by_encryption_type: NotRequired[ObjectCountByEncryptionTypeDict]
    public_access: NotRequired[BucketPublicAccessDict]
    region: NotRequired[str]
    replication_details: NotRequired[ReplicationDetailsDict]
    sensitivity_score: NotRequired[int]
    server_side_encryption: NotRequired[BucketServerSideEncryptionDict]
    shared_access: NotRequired[SharedAccessOrStr]
    size_in_bytes: NotRequired[int]
    size_in_bytes_compressed: NotRequired[int]
    tags: NotRequired[list[KeyValuePairDict]]
    unclassifiable_object_count: NotRequired[ObjectLevelStatisticsDict]
    unclassifiable_object_size_in_bytes: NotRequired[ObjectLevelStatisticsDict]
    versioning: NotRequired[bool]
