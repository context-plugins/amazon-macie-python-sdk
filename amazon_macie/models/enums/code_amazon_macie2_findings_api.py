from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonMacie2FindingsApi(str, Enum):
    """Specifies whether occurrences of sensitive data can be retrieved for the finding. Possible values are: AVAILABLE,
    the sensitive data can be retrieved; and, UNAVAILABLE, the sensitive data can't be retrieved. If this value is
    UNAVAILABLE, the reasons array indicates why the data can't be retrieved."""

    AVAILABLE = "AVAILABLE"
    UNAVAILABLE = "UNAVAILABLE"

    __str__ = str.__str__


CodeAmazonMacie2FindingsApiOrStr: TypeAlias = Annotated[
    CodeAmazonMacie2FindingsApi | str, open_enum_validator(CodeAmazonMacie2FindingsApi)
]
