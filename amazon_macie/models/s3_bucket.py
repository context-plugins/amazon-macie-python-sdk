from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .bucket_public_access import BucketPublicAccess, BucketPublicAccessDict
from .enums.allows_unencrypted_object_uploads import AllowsUnencryptedObjectUploadsOrStr
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .s3_bucket_owner import S3BucketOwner, S3BucketOwnerDict
from .server_side_encryption import ServerSideEncryption, ServerSideEncryptionDict


class S3Bucket(SdkBaseModel):
    allows_unencrypted_object_uploads: Optional[AllowsUnencryptedObjectUploadsOrStr] = Field(
        default=UNSET, alias="allowsUnencryptedObjectUploads"
    )
    """Specifies whether the bucket policy for the bucket requires server-side encryption of objects when objects are
    added to the bucket. Possible values are: FALSE - The bucket policy requires server-side encryption of new objects.
    PutObject requests must include a valid server-side encryption header. TRUE - The bucket doesn't have a bucket
    policy or it has a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy
    exists, it doesn't require PutObject requests to include a valid server-side encryption header. UNKNOWN - Amazon
    Macie can't determine whether the buc"""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the bucket."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the bucket was created. This value can also indicate
    when changes such as edits to the bucket's policy were most recently made to the bucket, relative to when the
    finding was created or last updated."""

    default_server_side_encryption: Optional[ServerSideEncryption] = Field(
        default=UNSET, alias="defaultServerSideEncryption"
    )
    name: Optional[str] = UNSET
    """The name of the bucket."""

    owner: Optional[S3BucketOwner] = UNSET
    public_access: Optional[BucketPublicAccess] = Field(default=UNSET, alias="publicAccess")
    tags: Optional[list[KeyValuePair]] = UNSET
    """The tags that are associated with the bucket."""


class S3BucketDict(TypedDict):
    allows_unencrypted_object_uploads: NotRequired[AllowsUnencryptedObjectUploadsOrStr]
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    default_server_side_encryption: NotRequired[ServerSideEncryptionDict]
    name: NotRequired[str]
    owner: NotRequired[S3BucketOwnerDict]
    public_access: NotRequired[BucketPublicAccessDict]
    tags: NotRequired[list[KeyValuePairDict]]
