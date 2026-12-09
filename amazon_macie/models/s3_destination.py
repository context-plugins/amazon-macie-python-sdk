from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Destination(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The name of the bucket. This must be the name of an existing general purpose bucket."""

    expected_bucket_owner: Optional[str] = Field(default=UNSET, alias="expectedBucketOwner")
    """The unique identifier (ID) for the Amazon Web Services account that owns the bucket. This must be the ID for the
    account that owns the specified bucket."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """The path prefix to use in the path to the location in the bucket. This prefix specifies where to store
    classification results in the bucket."""

    kms_key_arn: str = Field(alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) of the customer managed KMS key to use for encryption of the results. This must be
    the ARN of an existing, symmetric encryption KMS key that's enabled in the same Amazon Web Services Region as the
    bucket."""


class S3DestinationDict(TypedDict):
    bucket_name: str
    expected_bucket_owner: NotRequired[str]
    key_prefix: NotRequired[str]
    kms_key_arn: str
