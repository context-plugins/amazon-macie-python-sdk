from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketCountByEncryptionType(SdkBaseModel):
    kms_managed: Optional[int] = Field(default=UNSET, alias="kmsManaged")
    """The total number of buckets whose default encryption settings are configured to encrypt new objects with an KMS
    key, either an Amazon Web Services managed key or a customer managed key. By default, these buckets encrypt new
    objects automatically using DSSE-KMS or SSE-KMS encryption."""

    s3_managed: Optional[int] = Field(default=UNSET, alias="s3Managed")
    """The total number of buckets whose default encryption settings are configured to encrypt new objects with an
    Amazon S3 managed key. By default, these buckets encrypt new objects automatically using SSE-S3 encryption."""

    unencrypted: Optional[int] = UNSET
    """The total number of buckets that don't specify default server-side encryption behavior for new objects. Default
    encryption settings aren't configured for these buckets."""

    unknown: Optional[int] = UNSET
    """The total number of buckets that Amazon Macie doesn't have current encryption metadata for. For example, the
    buckets' permissions settings or a quota prevented Macie from retrieving the default encryption settings for the
    buckets."""


class BucketCountByEncryptionTypeDict(TypedDict):
    kms_managed: NotRequired[int]
    s3_managed: NotRequired[int]
    unencrypted: NotRequired[int]
    unknown: NotRequired[int]
