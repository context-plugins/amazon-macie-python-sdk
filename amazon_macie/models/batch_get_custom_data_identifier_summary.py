from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class BatchGetCustomDataIdentifierSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the custom data identifier."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the custom data identifier was created."""

    deleted: Optional[bool] = UNSET
    """Specifies whether the custom data identifier was deleted. If you delete a custom data identifier, Amazon Macie
    doesn't delete it permanently. Instead, it soft deletes the identifier."""

    description: Optional[str] = UNSET
    """The custom description of the custom data identifier."""

    id: Optional[str] = UNSET
    """The unique identifier for the custom data identifier."""

    name: Optional[str] = UNSET
    """The custom name of the custom data identifier."""


class BatchGetCustomDataIdentifierSummaryDict(TypedDict):
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    deleted: NotRequired[bool]
    description: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
