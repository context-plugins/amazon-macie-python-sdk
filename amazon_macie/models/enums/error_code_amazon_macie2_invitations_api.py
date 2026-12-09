from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeAmazonMacie2InvitationsApi(str, Enum):
    """The source of the issue or delay in processing the request."""

    CLIENT_ERROR = "ClientError"
    INTERNAL_ERROR = "InternalError"

    __str__ = str.__str__


ErrorCodeAmazonMacie2InvitationsApiOrStr: TypeAlias = Annotated[
    ErrorCodeAmazonMacie2InvitationsApi | str, open_enum_validator(ErrorCodeAmazonMacie2InvitationsApi)
]
