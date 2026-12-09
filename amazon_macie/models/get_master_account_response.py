from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invitation import Invitation, InvitationDict


class GetMasterAccountResponse(SdkBaseModel):
    master: Optional[Invitation] = UNSET


class GetMasterAccountResponseDict(TypedDict):
    master: NotRequired[InvitationDict]
