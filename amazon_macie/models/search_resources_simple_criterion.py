from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator import ComparatorOrStr
from .enums.key import KeyOrStr


class SearchResourcesSimpleCriterion(SdkBaseModel):
    comparator: Optional[ComparatorOrStr] = UNSET
    """The operator to use in the condition. Valid values are EQ (equals) and NE (not equals)."""

    key: Optional[KeyOrStr] = UNSET
    """The property to use in the condition."""

    values: Optional[list[str]] = UNSET
    """An array that lists one or more values to use in the condition. If you specify multiple values, Amazon Macie uses
    OR logic to join the values. Valid values for each supported property (key) are: ACCOUNT_ID - A string that
    represents the unique identifier for the Amazon Web Services account that owns the resource.
    AUTOMATED_DISCOVERY_MONITORING_STATUS - A string that represents an enumerated value that Macie defines for the
    BucketMetadata.automatedDiscoveryMonitoringStatus property of an S3 bucket. S3_BUCKET_EFFECTIVE_PERMISSION - A
    string that represents an enumerated value that Macie defines"""


class SearchResourcesSimpleCriterionDict(TypedDict):
    comparator: NotRequired[ComparatorOrStr]
    key: NotRequired[KeyOrStr]
    values: NotRequired[list[str]]
