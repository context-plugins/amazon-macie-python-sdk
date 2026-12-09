from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeNameAmazonMacie2JobsApi(str, Enum):
    """The property to sort the results by."""

    CREATED_AT = "createdAt"
    JOB_STATUS = "jobStatus"
    NAME = "name"
    JOB_TYPE = "jobType"

    __str__ = str.__str__


AttributeNameAmazonMacie2JobsApiOrStr: TypeAlias = Annotated[
    AttributeNameAmazonMacie2JobsApi | str, open_enum_validator(AttributeNameAmazonMacie2JobsApi)
]
