from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SharedAccess(str, Enum):
    """Specifies whether the bucket is shared with another Amazon Web Services account, an Amazon CloudFront origin
    access identity (OAI), or a CloudFront origin access control (OAC). Possible values are: EXTERNAL - The bucket is
    shared with one or more of the following or any combination of the following: a CloudFront OAI, a CloudFront OAC, or
    an Amazon Web Services account that isn't part of your Amazon Macie organization. INTERNAL - The bucket is shared
    with one or more Amazon Web Services accounts that are part of your Amazon Macie organization. It isn't shared with
    a CloudFront OAI or OAC. NOT_S"""

    EXTERNAL = "EXTERNAL"
    INTERNAL = "INTERNAL"
    NOT_SHARED = "NOT_SHARED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


SharedAccessOrStr: TypeAlias = Annotated[SharedAccess | str, open_enum_validator(SharedAccess)]
