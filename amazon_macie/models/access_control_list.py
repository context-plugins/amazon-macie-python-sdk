from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessControlList(SdkBaseModel):
    allows_public_read_access: Optional[bool] = Field(default=UNSET, alias="allowsPublicReadAccess")
    """Specifies whether the ACL grants the general public with read access permissions for the bucket."""

    allows_public_write_access: Optional[bool] = Field(default=UNSET, alias="allowsPublicWriteAccess")
    """Specifies whether the ACL grants the general public with write access permissions for the bucket."""


class AccessControlListDict(TypedDict):
    allows_public_read_access: NotRequired[bool]
    allows_public_write_access: NotRequired[bool]
