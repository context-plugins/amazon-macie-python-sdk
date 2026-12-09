from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_action import FindingAction, FindingActionDict
from .finding_actor import FindingActor, FindingActorDict


class PolicyDetails(SdkBaseModel):
    action: Optional[FindingAction] = UNSET
    actor: Optional[FindingActor] = UNSET


class PolicyDetailsDict(TypedDict):
    action: NotRequired[FindingActionDict]
    actor: NotRequired[FindingActorDict]
