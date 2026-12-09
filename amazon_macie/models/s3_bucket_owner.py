from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3BucketOwner(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the account that owns the bucket."""

    id: Optional[str] = UNSET
    """The canonical user ID for the account that owns the bucket."""


class S3BucketOwnerDict(TypedDict):
    display_name: NotRequired[str]
    id: NotRequired[str]
