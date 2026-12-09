from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryFinding(str, Enum):
    """The category of the finding. Possible values are: CLASSIFICATION, for a sensitive data finding; and, POLICY, for
    a policy finding."""

    CLASSIFICATION = "CLASSIFICATION"
    POLICY = "POLICY"

    __str__ = str.__str__


CategoryFindingOrStr: TypeAlias = Annotated[CategoryFinding | str, open_enum_validator(CategoryFinding)]
