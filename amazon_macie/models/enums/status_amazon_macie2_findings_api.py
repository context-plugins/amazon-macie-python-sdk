from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonMacie2FindingsApi(str, Enum):
    """The status of the request to retrieve occurrences of sensitive data reported by the finding. Possible values are:
    ERROR - An error occurred when Amazon Macie attempted to locate, retrieve, or encrypt the sensitive data. The error
    value indicates the nature of the error that occurred. PROCESSING - Macie is processing the request. SUCCESS - Macie
    successfully located, retrieved, and encrypted the sensitive data."""

    SUCCESS = "SUCCESS"
    PROCESSING = "PROCESSING"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusAmazonMacie2FindingsApiOrStr: TypeAlias = Annotated[
    StatusAmazonMacie2FindingsApi | str, open_enum_validator(StatusAmazonMacie2FindingsApi)
]
