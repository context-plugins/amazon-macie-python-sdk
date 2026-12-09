from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class FindingsFilterListItem(SdkBaseModel):
    action: Optional[ActionOrStr] = UNSET
    """The action that's performed on findings that match the filter criteria. Possible values are: ARCHIVE, suppress
    (automatically archive) the findings; and, NOOP, don't perform any action on the findings."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the filter."""

    id: Optional[str] = UNSET
    """The unique identifier for the filter."""

    name: Optional[str] = UNSET
    """The custom name of the filter."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies which tags (keys and values) are associated with the filter."""


class FindingsFilterListItemDict(TypedDict):
    action: NotRequired[ActionOrStr]
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
