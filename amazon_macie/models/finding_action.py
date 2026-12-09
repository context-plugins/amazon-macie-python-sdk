from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_call_details import ApiCallDetails, ApiCallDetailsDict
from .enums.action_type import ActionTypeOrStr


class FindingAction(SdkBaseModel):
    action_type: Optional[ActionTypeOrStr] = Field(default=UNSET, alias="actionType")
    """The type of action that occurred for the affected resource. This value is typically AWS_API_CALL, which indicates
    that an entity invoked an API operation for the resource."""

    api_call_details: Optional[ApiCallDetails] = Field(default=UNSET, alias="apiCallDetails")


class FindingActionDict(TypedDict):
    action_type: NotRequired[ActionTypeOrStr]
    api_call_details: NotRequired[ApiCallDetailsDict]
