from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.storage_class import StorageClassOrStr
from .key_value_pair import KeyValuePair, KeyValuePairDict
from .server_side_encryption import ServerSideEncryption, ServerSideEncryptionDict


class S3Object(SdkBaseModel):
    bucket_arn: Optional[str] = Field(default=UNSET, alias="bucketArn")
    """The Amazon Resource Name (ARN) of the bucket that contains the object."""

    e_tag: Optional[str] = Field(default=UNSET, alias="eTag")
    """The entity tag (ETag) that identifies the affected version of the object. If the object was overwritten or
    changed after Amazon Macie produced the finding, this value might be different from the current ETag for the
    object."""

    extension: Optional[str] = UNSET
    """The file name extension of the object. If the object doesn't have a file name extension, this value is ""."""

    key: Optional[str] = UNSET
    """The full name (key) of the object, including the object's prefix if applicable."""

    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModified")
    """The date and time, in UTC and extended ISO 8601 format, when the object was last modified."""

    path: Optional[str] = UNSET
    """The full path to the affected object, including the name of the affected bucket and the object's name (key)."""

    public_access: Optional[bool] = Field(default=UNSET, alias="publicAccess")
    """Specifies whether the object is publicly accessible due to the combination of permissions settings that apply to
    the object."""

    server_side_encryption: Optional[ServerSideEncryption] = Field(default=UNSET, alias="serverSideEncryption")
    size: Optional[int] = UNSET
    """The total storage size, in bytes, of the object."""

    storage_class: Optional[StorageClassOrStr] = Field(default=UNSET, alias="storageClass")
    """The storage class of the object."""

    tags: Optional[list[KeyValuePair]] = UNSET
    """The tags that are associated with the object."""

    version_id: Optional[str] = Field(default=UNSET, alias="versionId")
    """The identifier for the affected version of the object."""


class S3ObjectDict(TypedDict):
    bucket_arn: NotRequired[str]
    e_tag: NotRequired[str]
    extension: NotRequired[str]
    key: NotRequired[str]
    last_modified: NotRequired[RFC3339DateTime]
    path: NotRequired[str]
    public_access: NotRequired[bool]
    server_side_encryption: NotRequired[ServerSideEncryptionDict]
    size: NotRequired[int]
    storage_class: NotRequired[StorageClassOrStr]
    tags: NotRequired[list[KeyValuePairDict]]
    version_id: NotRequired[str]
