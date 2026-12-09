from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency import CurrencyOrStr
from .enums.type_amazon_macie2_usage_api import TypeAmazonMacie2UsageApiOrStr
from .service_limit import ServiceLimit, ServiceLimitDict


class UsageByAccount(SdkBaseModel):
    currency: Optional[CurrencyOrStr] = UNSET
    """The type of currency that the value for the metric (estimatedCost) is reported in."""

    estimated_cost: Optional[str] = Field(default=UNSET, alias="estimatedCost")
    """The estimated value for the metric."""

    service_limit: Optional[ServiceLimit] = Field(default=UNSET, alias="serviceLimit")
    type_: Optional[TypeAmazonMacie2UsageApiOrStr] = Field(default=UNSET, alias="type")
    """The name of the metric. Possible values are: AUTOMATED_OBJECT_MONITORING, to monitor S3 objects for automated
    sensitive data discovery; AUTOMATED_SENSITIVE_DATA_DISCOVERY, to analyze S3 objects for automated sensitive data
    discovery; DATA_INVENTORY_EVALUATION, to monitor S3 buckets; and, SENSITIVE_DATA_DISCOVERY, to run classification
    jobs."""


class UsageByAccountDict(TypedDict):
    currency: NotRequired[CurrencyOrStr]
    estimated_cost: NotRequired[str]
    service_limit: NotRequired[ServiceLimitDict]
    type_: NotRequired[TypeAmazonMacie2UsageApiOrStr]
