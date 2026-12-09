from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_macie_members_request import StatusMacieMembersRequestOrStr


class MacieMembersRequest(SdkBaseModel):
    status: StatusMacieMembersRequestOrStr
    """Specifies the new status for the account. Valid values are: ENABLED, resume all Amazon Macie activities for the
    account; and, PAUSED, suspend all Macie activities for the account."""


class MacieMembersRequestDict(TypedDict):
    status: StatusMacieMembersRequestOrStr
