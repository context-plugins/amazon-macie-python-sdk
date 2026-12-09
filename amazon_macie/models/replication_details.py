from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplicationDetails(SdkBaseModel):
    replicated: Optional[bool] = UNSET
    """Specifies whether the bucket is configured to replicate one or more objects to any destination."""

    replicated_externally: Optional[bool] = Field(default=UNSET, alias="replicatedExternally")
    """Specifies whether the bucket is configured to replicate one or more objects to a bucket for an Amazon Web
    Services account that isn't part of your Amazon Macie organization. An Amazon Macie organization is a set of Macie
    accounts that are centrally managed as a group of related accounts through Organizations or by Macie invitation."""

    replication_accounts: Optional[list[str]] = Field(default=UNSET, alias="replicationAccounts")
    """An array of Amazon Web Services account IDs, one for each Amazon Web Services account that owns a bucket that the
    bucket is configured to replicate one or more objects to."""


class ReplicationDetailsDict(TypedDict):
    replicated: NotRequired[bool]
    replicated_externally: NotRequired[bool]
    replication_accounts: NotRequired[list[str]]
