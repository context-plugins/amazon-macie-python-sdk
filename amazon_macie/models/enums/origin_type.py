from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OriginType(str, Enum):
    """Specifies how Amazon Macie found the sensitive data that produced the finding. Possible values are:
    SENSITIVE_DATA_DISCOVERY_JOB, for a classification job; and, AUTOMATED_SENSITIVE_DATA_DISCOVERY, for automated
    sensitive data discovery."""

    SENSITIVE_DATA_DISCOVERY_JOB = "SENSITIVE_DATA_DISCOVERY_JOB"
    AUTOMATED_SENSITIVE_DATA_DISCOVERY = "AUTOMATED_SENSITIVE_DATA_DISCOVERY"

    __str__ = str.__str__


OriginTypeOrStr: TypeAlias = Annotated[OriginType | str, open_enum_validator(OriginType)]
