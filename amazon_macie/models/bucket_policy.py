from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BucketPolicy(SdkBaseModel):
    allows_public_read_access: Optional[bool] = Field(default=UNSET, alias="allowsPublicReadAccess")
    """Specifies whether the bucket policy allows the general public to have read access to the bucket."""

    allows_public_write_access: Optional[bool] = Field(default=UNSET, alias="allowsPublicWriteAccess")
    """Specifies whether the bucket policy allows the general public to have write access to the bucket."""


class BucketPolicyDict(TypedDict):
    allows_public_read_access: NotRequired[bool]
    allows_public_write_access: NotRequired[bool]
