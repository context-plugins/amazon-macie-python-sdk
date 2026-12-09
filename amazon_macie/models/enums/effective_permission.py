from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EffectivePermission(str, Enum):
    """Specifies whether the bucket is publicly accessible due to the combination of permissions settings that apply to
    the bucket. Possible values are: NOT_PUBLIC - The bucket isn't publicly accessible. PUBLIC - The bucket is publicly
    accessible. UNKNOWN - Amazon Macie can't determine whether the bucket is publicly accessible."""

    PUBLIC = "PUBLIC"
    NOT_PUBLIC = "NOT_PUBLIC"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


EffectivePermissionOrStr: TypeAlias = Annotated[EffectivePermission | str, open_enum_validator(EffectivePermission)]
