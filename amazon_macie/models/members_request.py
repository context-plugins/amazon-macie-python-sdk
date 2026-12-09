from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_detail import AccountDetail, AccountDetailDict


class MembersRequest(SdkBaseModel):
    account: AccountDetail
    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that specifies the tags to associate with the account in Amazon Macie. An account can
    have a maximum of 50 tags. Each tag consists of a tag key and an associated tag value. The maximum length of a tag
    key is 128 characters. The maximum length of a tag value is 256 characters."""


class MembersRequestDict(TypedDict):
    account: AccountDetailDict
    tags: NotRequired[dict[str, str]]
