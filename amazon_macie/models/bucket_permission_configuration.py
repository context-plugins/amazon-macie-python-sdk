from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_level_permissions import AccountLevelPermissions, AccountLevelPermissionsDict
from .bucket_level_permissions import BucketLevelPermissions, BucketLevelPermissionsDict


class BucketPermissionConfiguration(SdkBaseModel):
    account_level_permissions: Optional[AccountLevelPermissions] = Field(default=UNSET, alias="accountLevelPermissions")
    bucket_level_permissions: Optional[BucketLevelPermissions] = Field(default=UNSET, alias="bucketLevelPermissions")


class BucketPermissionConfigurationDict(TypedDict):
    account_level_permissions: NotRequired[AccountLevelPermissionsDict]
    bucket_level_permissions: NotRequired[BucketLevelPermissionsDict]
