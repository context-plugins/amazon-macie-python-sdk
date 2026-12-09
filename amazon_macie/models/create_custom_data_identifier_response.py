from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCustomDataIdentifierResponse(SdkBaseModel):
    custom_data_identifier_id: Optional[str] = Field(default=UNSET, alias="customDataIdentifierId")
    """The unique identifier for the custom data identifier that was created."""


class CreateCustomDataIdentifierResponseDict(TypedDict):
    custom_data_identifier_id: NotRequired[str]
