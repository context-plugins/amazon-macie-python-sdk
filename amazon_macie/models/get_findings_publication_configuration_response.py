from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_hub_configuration import SecurityHubConfiguration, SecurityHubConfigurationDict


class GetFindingsPublicationConfigurationResponse(SdkBaseModel):
    security_hub_configuration: Optional[SecurityHubConfiguration] = Field(
        default=UNSET, alias="securityHubConfiguration"
    )


class GetFindingsPublicationConfigurationResponseDict(TypedDict):
    security_hub_configuration: NotRequired[SecurityHubConfigurationDict]
