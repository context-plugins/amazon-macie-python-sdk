from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsService(SdkBaseModel):
    invoked_by: Optional[str] = Field(default=UNSET, alias="invokedBy")
    """The name of the Amazon Web Service that performed the action."""


class AwsServiceDict(TypedDict):
    invoked_by: NotRequired[str]
