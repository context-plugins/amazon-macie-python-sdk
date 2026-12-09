from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_context_attributes import SessionContextAttributes, SessionContextAttributesDict
from .session_issuer import SessionIssuer, SessionIssuerDict


class SessionContext(SdkBaseModel):
    attributes: Optional[SessionContextAttributes] = UNSET
    session_issuer: Optional[SessionIssuer] = Field(default=UNSET, alias="sessionIssuer")


class SessionContextDict(TypedDict):
    attributes: NotRequired[SessionContextAttributesDict]
    session_issuer: NotRequired[SessionIssuerDict]
