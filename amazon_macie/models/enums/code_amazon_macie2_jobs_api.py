from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonMacie2JobsApi(str, Enum):
    """Specifies whether any account- or bucket-level access errors occurred when the job ran. For a recurring job, this
    value indicates the error status of the job's most recent run. Possible values are: ERROR - One or more errors
    occurred. Amazon Macie didn't process all the data specified for the job. NONE - No errors occurred. Macie processed
    all the data specified for the job."""

    NONE = "NONE"
    ERROR = "ERROR"

    __str__ = str.__str__


CodeAmazonMacie2JobsApiOrStr: TypeAlias = Annotated[
    CodeAmazonMacie2JobsApi | str, open_enum_validator(CodeAmazonMacie2JobsApi)
]
