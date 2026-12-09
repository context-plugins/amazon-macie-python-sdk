from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_hub_configuration import SecurityHubConfiguration, SecurityHubConfigurationDict


class FindingsPublicationConfigurationRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive token that you provide to ensure the idempotency of the request."""

    security_hub_configuration: Optional[SecurityHubConfiguration] = Field(
        default=UNSET, alias="securityHubConfiguration"
    )


class FindingsPublicationConfigurationRequestDict(TypedDict):
    client_token: NotRequired[str]
    security_hub_configuration: NotRequired[SecurityHubConfigurationDict]
