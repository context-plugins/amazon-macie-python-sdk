from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedDataIdentifierSelectorJobsRequest(str, Enum):
    """The selection type to apply when determining which managed data identifiers the job uses to analyze data. Valid
    values are: ALL - Use all managed data identifiers. If you specify this value, don't specify any values for the
    managedDataIdentifierIds property. EXCLUDE - Use all managed data identifiers except the ones specified by the
    managedDataIdentifierIds property. INCLUDE - Use only the managed data identifiers specified by the
    managedDataIdentifierIds property. NONE - Don't use any managed data identifiers. If you specify this value, specify
    at least one value for the customDataIdentifierI"""

    ALL = "ALL"
    EXCLUDE = "EXCLUDE"
    INCLUDE = "INCLUDE"
    NONE = "NONE"
    RECOMMENDED = "RECOMMENDED"

    __str__ = str.__str__


ManagedDataIdentifierSelectorJobsRequestOrStr: TypeAlias = Annotated[
    ManagedDataIdentifierSelectorJobsRequest | str, open_enum_validator(ManagedDataIdentifierSelectorJobsRequest)
]
