from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetrievalMode(str, Enum):
    """The access method that's used to retrieve sensitive data from affected S3 objects. Valid values are: ASSUME_ROLE,
    assume an IAM role that is in the affected Amazon Web Services account and delegates access to Amazon Macie
    (roleName); and, CALLER_CREDENTIALS, use the credentials of the IAM user who requests the sensitive data."""

    CALLER_CREDENTIALS = "CALLER_CREDENTIALS"
    ASSUME_ROLE = "ASSUME_ROLE"

    __str__ = str.__str__


RetrievalModeOrStr: TypeAlias = Annotated[RetrievalMode | str, open_enum_validator(RetrievalMode)]
