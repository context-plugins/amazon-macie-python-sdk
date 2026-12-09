from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionType(str, Enum):
    """The type of action that occurred for the affected resource. This value is typically AWS_API_CALL, which indicates
    that an entity invoked an API operation for the resource."""

    AWS_API_CALL = "AWS_API_CALL"

    __str__ = str.__str__


ActionTypeOrStr: TypeAlias = Annotated[ActionType | str, open_enum_validator(ActionType)]
