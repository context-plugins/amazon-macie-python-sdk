from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_usage_statistics_sort_by import KeyUsageStatisticsSortByOrStr
from .enums.order_by_amazon_macie2_usage_api import OrderByAmazonMacie2UsageApiOrStr


class UsageStatisticsSortBy(SdkBaseModel):
    key: Optional[KeyUsageStatisticsSortByOrStr] = UNSET
    """The field to sort the results by."""

    order_by: Optional[OrderByAmazonMacie2UsageApiOrStr] = Field(default=UNSET, alias="orderBy")
    """The sort order to apply to the results, based on the value for the field specified by the key property. Valid
    values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order."""


class UsageStatisticsSortByDict(TypedDict):
    key: NotRequired[KeyUsageStatisticsSortByOrStr]
    order_by: NotRequired[OrderByAmazonMacie2UsageApiOrStr]
