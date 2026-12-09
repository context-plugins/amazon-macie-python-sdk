from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reveal_configuration import RevealConfiguration, RevealConfigurationDict
from .update_retrieval_configuration import UpdateRetrievalConfiguration, UpdateRetrievalConfigurationDict


class RevealConfigurationRequest(SdkBaseModel):
    configuration: RevealConfiguration
    retrieval_configuration: Optional[UpdateRetrievalConfiguration] = Field(
        default=UNSET, alias="retrievalConfiguration"
    )


class RevealConfigurationRequestDict(TypedDict):
    configuration: RevealConfigurationDict
    retrieval_configuration: NotRequired[UpdateRetrievalConfigurationDict]
