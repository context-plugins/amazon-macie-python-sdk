from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator_tag_scope_term import ComparatorTagScopeTermOrStr
from .enums.target import TargetOrStr
from .tag_value_pair import TagValuePair, TagValuePairDict


class TagScopeTerm(SdkBaseModel):
    comparator: Optional[ComparatorTagScopeTermOrStr] = UNSET
    """The operator to use in the condition. Valid values are EQ (equals) or NE (not equals)."""

    key: Optional[str] = UNSET
    """The object property to use in the condition. The only valid value is TAG."""

    tag_values: Optional[list[TagValuePair]] = Field(default=UNSET, alias="tagValues")
    """The tag keys or tag key and value pairs to use in the condition. To specify only tag keys in a condition, specify
    the keys in this array and set the value for each associated tag value to an empty string."""

    target: Optional[TargetOrStr] = UNSET
    """The type of object to apply the condition to."""


class TagScopeTermDict(TypedDict):
    comparator: NotRequired[ComparatorTagScopeTermOrStr]
    key: NotRequired[str]
    tag_values: NotRequired[list[TagValuePairDict]]
    target: NotRequired[TargetOrStr]
