from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit import UnitOrStr


class ServiceLimit(SdkBaseModel):
    is_service_limited: Optional[bool] = Field(default=UNSET, alias="isServiceLimited")
    """Specifies whether the account has met the quota that corresponds to the metric specified by the
    UsageByAccount.type field in the response."""

    unit: Optional[UnitOrStr] = UNSET
    """The unit of measurement for the value specified by the value field."""

    value: Optional[int] = UNSET
    """The value for the metric specified by the UsageByAccount.type field in the response."""


class ServiceLimitDict(TypedDict):
    is_service_limited: NotRequired[bool]
    unit: NotRequired[UnitOrStr]
    value: NotRequired[int]
