from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonMacie2FindingsApi(str, Enum):
    """The type of entity that performed the action."""

    ASSUMED_ROLE = "AssumedRole"
    IAM_USER = "IAMUser"
    FEDERATED_USER = "FederatedUser"
    ROOT = "Root"
    AWS_ACCOUNT = "AWSAccount"
    AWS_SERVICE = "AWSService"

    __str__ = str.__str__


TypeAmazonMacie2FindingsApiOrStr: TypeAlias = Annotated[
    TypeAmazonMacie2FindingsApi | str, open_enum_validator(TypeAmazonMacie2FindingsApi)
]
