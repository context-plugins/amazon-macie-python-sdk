from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator_amazon_macie2_usage_api import ComparatorAmazonMacie2UsageApiOrStr
from .enums.key_amazon_macie2_usage_api import KeyAmazonMacie2UsageApiOrStr


class UsageStatisticsFilter(SdkBaseModel):
    comparator: Optional[ComparatorAmazonMacie2UsageApiOrStr] = UNSET
    """The operator to use in the condition. If the value for the key property is accountId, this value must be
    CONTAINS. If the value for the key property is any other supported field, this value can be EQ, GT, GTE, LT, LTE, or
    NE."""

    key: Optional[KeyAmazonMacie2UsageApiOrStr] = UNSET
    """The field to use in the condition."""

    values: Optional[list[str]] = UNSET
    """An array that lists values to use in the condition, based on the value for the field specified by the key
    property. If the value for the key property is accountId, this array can specify multiple values. Otherwise, this
    array can specify only one value. Valid values for each supported field are: accountId - The unique identifier for
    an Amazon Web Services account. freeTrialStartDate - The date and time, in UTC and extended ISO 8601 format, when
    the Amazon Macie free trial started for an account. serviceLimit - A Boolean (true or false) value that indicates
    whether an account has reached its mo"""


class UsageStatisticsFilterDict(TypedDict):
    comparator: NotRequired[ComparatorAmazonMacie2UsageApiOrStr]
    key: NotRequired[KeyAmazonMacie2UsageApiOrStr]
    values: NotRequired[list[str]]
