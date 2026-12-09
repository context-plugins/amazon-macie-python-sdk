from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retrieval_configuration import RetrievalConfiguration, RetrievalConfigurationDict
from .reveal_configuration import RevealConfiguration, RevealConfigurationDict


class UpdateRevealConfigurationResponse(SdkBaseModel):
    configuration: Optional[RevealConfiguration] = UNSET
    retrieval_configuration: Optional[RetrievalConfiguration] = Field(default=UNSET, alias="retrievalConfiguration")


class UpdateRevealConfigurationResponseDict(TypedDict):
    configuration: NotRequired[RevealConfigurationDict]
    retrieval_configuration: NotRequired[RetrievalConfigurationDict]
