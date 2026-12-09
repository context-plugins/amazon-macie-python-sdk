from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DatasourcesS3StatisticsRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The unique identifier for the Amazon Web Services account."""


class DatasourcesS3StatisticsRequestDict(TypedDict):
    account_id: NotRequired[str]
