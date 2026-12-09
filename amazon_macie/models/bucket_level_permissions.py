from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_control_list import AccessControlList, AccessControlListDict
from .block_public_access import BlockPublicAccess, BlockPublicAccessDict
from .bucket_policy import BucketPolicy, BucketPolicyDict


class BucketLevelPermissions(SdkBaseModel):
    access_control_list: Optional[AccessControlList] = Field(default=UNSET, alias="accessControlList")
    block_public_access: Optional[BlockPublicAccess] = Field(default=UNSET, alias="blockPublicAccess")
    bucket_policy: Optional[BucketPolicy] = Field(default=UNSET, alias="bucketPolicy")


class BucketLevelPermissionsDict(TypedDict):
    access_control_list: NotRequired[AccessControlListDict]
    block_public_access: NotRequired[BlockPublicAccessDict]
    bucket_policy: NotRequired[BucketPolicyDict]
