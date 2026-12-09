from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonMacie2ResourceProfilesApi(str, Enum):
    """The type of data identifier that detected the sensitive data. Possible values are: CUSTOM, for a custom data
    identifier; and, MANAGED, for a managed data identifier."""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"

    __str__ = str.__str__


TypeAmazonMacie2ResourceProfilesApiOrStr: TypeAlias = Annotated[
    TypeAmazonMacie2ResourceProfilesApi | str, open_enum_validator(TypeAmazonMacie2ResourceProfilesApi)
]
