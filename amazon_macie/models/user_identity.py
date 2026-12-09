from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assumed_role import AssumedRole, AssumedRoleDict
from .aws_account import AwsAccount, AwsAccountDict
from .aws_service import AwsService, AwsServiceDict
from .enums.type_amazon_macie2_findings_api import TypeAmazonMacie2FindingsApiOrStr
from .federated_user import FederatedUser, FederatedUserDict
from .iam_user import IamUser, IamUserDict
from .user_identity_root import UserIdentityRoot, UserIdentityRootDict


class UserIdentity(SdkBaseModel):
    assumed_role: Optional[AssumedRole] = Field(default=UNSET, alias="assumedRole")
    aws_account: Optional[AwsAccount] = Field(default=UNSET, alias="awsAccount")
    aws_service: Optional[AwsService] = Field(default=UNSET, alias="awsService")
    federated_user: Optional[FederatedUser] = Field(default=UNSET, alias="federatedUser")
    iam_user: Optional[IamUser] = Field(default=UNSET, alias="iamUser")
    root: Optional[UserIdentityRoot] = UNSET
    type_: Optional[TypeAmazonMacie2FindingsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of entity that performed the action."""


class UserIdentityDict(TypedDict):
    assumed_role: NotRequired[AssumedRoleDict]
    aws_account: NotRequired[AwsAccountDict]
    aws_service: NotRequired[AwsServiceDict]
    federated_user: NotRequired[FederatedUserDict]
    iam_user: NotRequired[IamUserDict]
    root: NotRequired[UserIdentityRootDict]
    type_: NotRequired[TypeAmazonMacie2FindingsApiOrStr]
