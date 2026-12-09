from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .allow_list_criteria import AllowListCriteria, AllowListCriteriaDict
from .allow_list_status import AllowListStatus, AllowListStatusDict


class GetAllowListResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the allow list."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the allow list was created in Amazon Macie."""

    criteria: Optional[AllowListCriteria] = UNSET
    description: Optional[str] = UNSET
    """The custom description of the allow list."""

    id: Optional[str] = UNSET
    """The unique identifier for the allow list."""

    name: Optional[str] = UNSET
    """The custom name of the allow list."""

    status: Optional[AllowListStatus] = UNSET
    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies which tags (keys and values) are associated with the allow list."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in UTC and extended ISO 8601 format, when the allow list's settings were most recently changed
    in Amazon Macie."""


class GetAllowListResponseDict(TypedDict):
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    criteria: NotRequired[AllowListCriteriaDict]
    description: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[AllowListStatusDict]
    tags: NotRequired[dict[str, str]]
    updated_at: NotRequired[RFC3339DateTime]
