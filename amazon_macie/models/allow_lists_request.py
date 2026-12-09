from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .allow_list_criteria import AllowListCriteria, AllowListCriteriaDict


class AllowListsRequest(SdkBaseModel):
    client_token: str = Field(alias="clientToken")
    """A unique, case-sensitive token that you provide to ensure the idempotency of the request."""

    criteria: AllowListCriteria
    description: Optional[str] = UNSET
    """A custom description of the allow list. The description can contain as many as 512 characters."""

    name: str
    """A custom name for the allow list. The name can contain as many as 128 characters."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies the tags to associate with the allow list. An allow list can have a
    maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag key is
    128 characters. The maximum length of a tag value is 256 characters."""


class AllowListsRequestDict(TypedDict):
    client_token: str
    criteria: AllowListCriteriaDict
    description: NotRequired[str]
    name: str
    tags: NotRequired[dict[str, str]]
