from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """A map of key-value pairs that specifies the tags to associate with the resource. A resource can have a maximum of
    50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is 128
    characters. The maximum length of a tag value is 256 characters."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
