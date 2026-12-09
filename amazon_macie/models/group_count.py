from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupCount(SdkBaseModel):
    count: Optional[int] = UNSET
    """The total number of findings in the group of query results."""

    group_key: Optional[str] = Field(default=UNSET, alias="groupKey")
    """The name of the property that defines the group in the query results, as specified by the groupBy property in the
    query request."""


class GroupCountDict(TypedDict):
    count: NotRequired[int]
    group_key: NotRequired[str]
