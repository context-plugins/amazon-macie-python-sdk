from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyListJobsFilterTerm(str, Enum):
    """The property to use to filter the results."""

    JOB_TYPE = "jobType"
    JOB_STATUS = "jobStatus"
    CREATED_AT = "createdAt"
    NAME = "name"

    __str__ = str.__str__


KeyListJobsFilterTermOrStr: TypeAlias = Annotated[
    KeyListJobsFilterTerm | str, open_enum_validator(KeyListJobsFilterTerm)
]
