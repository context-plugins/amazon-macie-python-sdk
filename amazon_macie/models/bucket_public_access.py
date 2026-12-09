from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bucket_permission_configuration import BucketPermissionConfiguration, BucketPermissionConfigurationDict
from .enums.effective_permission import EffectivePermissionOrStr


class BucketPublicAccess(SdkBaseModel):
    effective_permission: Optional[EffectivePermissionOrStr] = Field(default=UNSET, alias="effectivePermission")
    """Specifies whether the bucket is publicly accessible due to the combination of permissions settings that apply to
    the bucket. Possible values are: NOT_PUBLIC - The bucket isn't publicly accessible. PUBLIC - The bucket is publicly
    accessible. UNKNOWN - Amazon Macie can't determine whether the bucket is publicly accessible."""

    permission_configuration: Optional[BucketPermissionConfiguration] = Field(
        default=UNSET, alias="permissionConfiguration"
    )


class BucketPublicAccessDict(TypedDict):
    effective_permission: NotRequired[EffectivePermissionOrStr]
    permission_configuration: NotRequired[BucketPermissionConfigurationDict]
