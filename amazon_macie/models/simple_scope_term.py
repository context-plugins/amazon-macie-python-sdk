from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator_simple_scope_term import ComparatorSimpleScopeTermOrStr
from .enums.key_simple_scope_term import KeySimpleScopeTermOrStr


class SimpleScopeTerm(SdkBaseModel):
    comparator: Optional[ComparatorSimpleScopeTermOrStr] = UNSET
    """The operator to use in the condition. Valid values for each supported property (key) are: OBJECT_EXTENSION - EQ
    (equals) or NE (not equals) OBJECT_KEY - STARTS_WITH OBJECT_LAST_MODIFIED_DATE - EQ (equals), GT (greater than), GTE
    (greater than or equals), LT (less than), LTE (less than or equals), or NE (not equals) OBJECT_SIZE - EQ (equals),
    GT (greater than), GTE (greater than or equals), LT (less than), LTE (less than or equals), or NE (not equals)"""

    key: Optional[KeySimpleScopeTermOrStr] = UNSET
    """The object property to use in the condition."""

    values: Optional[list[str]] = UNSET
    """An array that lists the values to use in the condition. If the value for the key property is OBJECT_EXTENSION or
    OBJECT_KEY, this array can specify multiple values and Amazon Macie uses OR logic to join the values. Otherwise,
    this array can specify only one value. Valid values for each supported property (key) are: OBJECT_EXTENSION - A
    string that represents the file name extension of an object. For example: docx or pdf OBJECT_KEY - A string that
    represents the key prefix (folder name or path) of an object. For example: logs or awslogs/eventlogs. This value
    applies a condition to objects whose"""


class SimpleScopeTermDict(TypedDict):
    comparator: NotRequired[ComparatorSimpleScopeTermOrStr]
    key: NotRequired[KeySimpleScopeTermOrStr]
    values: NotRequired[list[str]]
