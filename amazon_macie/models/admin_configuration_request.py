from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdminConfigurationRequest(SdkBaseModel):
    auto_enable: bool = Field(alias="autoEnable")
    """Specifies whether to enable Amazon Macie automatically for accounts that are added to the organization in
    Organizations."""


class AdminConfigurationRequestDict(TypedDict):
    auto_enable: bool
