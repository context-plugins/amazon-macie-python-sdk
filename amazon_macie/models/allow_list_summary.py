from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AllowListSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the allow list."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the allow list was created in Amazon Macie."""

    description: Optional[str] = UNSET
    """The custom description of the allow list."""

    id: Optional[str] = UNSET
    """The unique identifier for the allow list."""

    name: Optional[str] = UNSET
    """The custom name of the allow list."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time, in UTC and extended ISO 8601 format, when the allow list's settings were most recently changed
    in Amazon Macie."""


class AllowListSummaryDict(TypedDict):
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
