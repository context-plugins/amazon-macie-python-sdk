from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_bucket import S3Bucket, S3BucketDict
from .s3_object import S3Object, S3ObjectDict


class ResourcesAffected(SdkBaseModel):
    s3_bucket: Optional[S3Bucket] = Field(default=UNSET, alias="s3Bucket")
    s3_object: Optional[S3Object] = Field(default=UNSET, alias="s3Object")


class ResourcesAffectedDict(TypedDict):
    s3_bucket: NotRequired[S3BucketDict]
    s3_object: NotRequired[S3ObjectDict]
