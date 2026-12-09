from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageClass(str, Enum):
    """The storage class of the object."""

    STANDARD = "STANDARD"
    REDUCED_REDUNDANCY = "REDUCED_REDUNDANCY"
    STANDARD_IA = "STANDARD_IA"
    INTELLIGENT_TIERING = "INTELLIGENT_TIERING"
    DEEP_ARCHIVE = "DEEP_ARCHIVE"
    ONEZONE_IA = "ONEZONE_IA"
    GLACIER = "GLACIER"
    GLACIER_IR = "GLACIER_IR"
    OUTPOSTS = "OUTPOSTS"

    __str__ = str.__str__


StorageClassOrStr: TypeAlias = Annotated[StorageClass | str, open_enum_validator(StorageClass)]
