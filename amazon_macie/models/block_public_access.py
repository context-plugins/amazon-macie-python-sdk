from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlockPublicAccess(SdkBaseModel):
    block_public_acls: Optional[bool] = Field(default=UNSET, alias="blockPublicAcls")
    """Specifies whether Amazon S3 blocks public access control lists (ACLs) for the bucket and objects in the
    bucket."""

    block_public_policy: Optional[bool] = Field(default=UNSET, alias="blockPublicPolicy")
    """Specifies whether Amazon S3 blocks public bucket policies for the bucket."""

    ignore_public_acls: Optional[bool] = Field(default=UNSET, alias="ignorePublicAcls")
    """Specifies whether Amazon S3 ignores public ACLs for the bucket and objects in the bucket."""

    restrict_public_buckets: Optional[bool] = Field(default=UNSET, alias="restrictPublicBuckets")
    """Specifies whether Amazon S3 restricts public bucket policies for the bucket."""


class BlockPublicAccessDict(TypedDict):
    block_public_acls: NotRequired[bool]
    block_public_policy: NotRequired[bool]
    ignore_public_acls: NotRequired[bool]
    restrict_public_buckets: NotRequired[bool]
