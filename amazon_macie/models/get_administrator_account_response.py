from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invitation import Invitation, InvitationDict


class GetAdministratorAccountResponse(SdkBaseModel):
    administrator: Optional[Invitation] = UNSET


class GetAdministratorAccountResponseDict(TypedDict):
    administrator: NotRequired[InvitationDict]
