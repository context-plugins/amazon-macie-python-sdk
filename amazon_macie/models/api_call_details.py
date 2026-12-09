from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ApiCallDetails(SdkBaseModel):
    api: Optional[str] = UNSET
    """The name of the operation that was invoked most recently and produced the finding."""

    api_service_name: Optional[str] = Field(default=UNSET, alias="apiServiceName")
    """The URL of the Amazon Web Services service that provides the operation, for example: s3.amazonaws.com."""

    first_seen: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstSeen")
    """The first date and time, in UTC and extended ISO 8601 format, when any operation was invoked and produced the
    finding."""

    last_seen: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSeen")
    """The most recent date and time, in UTC and extended ISO 8601 format, when the specified operation (api) was
    invoked and produced the finding."""


class ApiCallDetailsDict(TypedDict):
    api: NotRequired[str]
    api_service_name: NotRequired[str]
    first_seen: NotRequired[RFC3339DateTime]
    last_seen: NotRequired[RFC3339DateTime]
