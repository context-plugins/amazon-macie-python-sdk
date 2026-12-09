from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowsUnencryptedObjectUploads(str, Enum):
    """Specifies whether the bucket policy for the bucket requires server-side encryption of objects when objects are
    added to the bucket. Possible values are: FALSE - The bucket policy requires server-side encryption of new objects.
    PutObject requests must include a valid server-side encryption header. TRUE - The bucket doesn't have a bucket
    policy or it has a bucket policy that doesn't require server-side encryption of new objects. If a bucket policy
    exists, it doesn't require PutObject requests to include a valid server-side encryption header. UNKNOWN - Amazon
    Macie can't determine whether the buc"""

    TRUE = "TRUE"
    FALSE = "FALSE"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


AllowsUnencryptedObjectUploadsOrStr: TypeAlias = Annotated[
    AllowsUnencryptedObjectUploads | str, open_enum_validator(AllowsUnencryptedObjectUploads)
]
