from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sensitivity_aggregations import SensitivityAggregations, SensitivityAggregationsDict


class BucketStatisticsBySensitivity(SdkBaseModel):
    classification_error: Optional[SensitivityAggregations] = Field(default=UNSET, alias="classificationError")
    not_classified: Optional[SensitivityAggregations] = Field(default=UNSET, alias="notClassified")
    not_sensitive: Optional[SensitivityAggregations] = Field(default=UNSET, alias="notSensitive")
    sensitive: Optional[SensitivityAggregations] = UNSET


class BucketStatisticsBySensitivityDict(TypedDict):
    classification_error: NotRequired[SensitivityAggregationsDict]
    not_classified: NotRequired[SensitivityAggregationsDict]
    not_sensitive: NotRequired[SensitivityAggregationsDict]
    sensitive: NotRequired[SensitivityAggregationsDict]
