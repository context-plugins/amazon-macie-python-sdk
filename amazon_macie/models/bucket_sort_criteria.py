from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order_by import OrderByOrStr


class BucketSortCriteria(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="attributeName")
    """The name of the bucket property to sort the results by. This value can be one of the following properties that
    Amazon Macie defines as bucket metadata: accountId, bucketName, classifiableObjectCount, classifiableSizeInBytes,
    objectCount, sensitivityScore, or sizeInBytes."""

    order_by: Optional[OrderByOrStr] = Field(default=UNSET, alias="orderBy")
    """The sort order to apply to the results, based on the value specified by the attributeName property. Valid values
    are: ASC, sort the results in ascending order; and, DESC, sort the results in descending order."""


class BucketSortCriteriaDict(TypedDict):
    attribute_name: NotRequired[str]
    order_by: NotRequired[OrderByOrStr]
