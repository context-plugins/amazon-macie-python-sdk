from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Code(str, Enum):
    """The current status of the allow list. If the list's criteria specify a regular expression (regex), this value is
    typically OK. Amazon Macie can compile the expression. If the list's criteria specify an S3 object, possible values
    are: OK - Macie can retrieve and parse the contents of the object. S3_OBJECT_ACCESS_DENIED - Macie isn't allowed to
    access the object or the object is encrypted with a customer managed KMS key that Macie isn't allowed to use. Check
    the bucket policy and other permissions settings for the bucket and the object. If the object is encrypted, also
    ensure that it's encrypted"""

    OK = "OK"
    S3_OBJECT_NOT_FOUND = "S3_OBJECT_NOT_FOUND"
    S3_USER_ACCESS_DENIED = "S3_USER_ACCESS_DENIED"
    S3_OBJECT_ACCESS_DENIED = "S3_OBJECT_ACCESS_DENIED"
    S3_THROTTLED = "S3_THROTTLED"
    S3_OBJECT_OVERSIZE = "S3_OBJECT_OVERSIZE"
    S3_OBJECT_EMPTY = "S3_OBJECT_EMPTY"
    UNKNOWN_ERROR = "UNKNOWN_ERROR"

    __str__ = str.__str__


CodeOrStr: TypeAlias = Annotated[Code | str, open_enum_validator(Code)]
