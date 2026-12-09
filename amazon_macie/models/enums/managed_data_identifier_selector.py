from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedDataIdentifierSelector(str, Enum):
    """The selection type that determines which managed data identifiers the job uses when it analyzes data. Possible
    values are: ALL - Use all managed data identifiers. EXCLUDE - Use all managed data identifiers except the ones
    specified by the managedDataIdentifierIds property. INCLUDE - Use only the managed data identifiers specified by the
    managedDataIdentifierIds property. NONE - Don't use any managed data identifiers. Use only custom data identifiers
    (customDataIdentifierIds). RECOMMENDED (default) - Use the recommended set of managed data identifiers. If this
    value is null, the job uses the re"""

    ALL = "ALL"
    EXCLUDE = "EXCLUDE"
    INCLUDE = "INCLUDE"
    NONE = "NONE"
    RECOMMENDED = "RECOMMENDED"

    __str__ = str.__str__


ManagedDataIdentifierSelectorOrStr: TypeAlias = Annotated[
    ManagedDataIdentifierSelector | str, open_enum_validator(ManagedDataIdentifierSelector)
]
