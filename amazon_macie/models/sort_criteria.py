from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order_by_search_resources_sort_criteria import OrderBySearchResourcesSortCriteriaOrStr


class SortCriteria(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="attributeName")
    """The name of the property to sort the results by. Valid values are: count, createdAt,
    policyDetails.action.apiCallDetails.firstSeen, policyDetails.action.apiCallDetails.lastSeen, resourcesAffected,
    severity.score, type, and updatedAt."""

    order_by: Optional[OrderBySearchResourcesSortCriteriaOrStr] = Field(default=UNSET, alias="orderBy")
    """The sort order to apply to the results, based on the value for the property specified by the attributeName
    property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending
    order."""


class SortCriteriaDict(TypedDict):
    attribute_name: NotRequired[str]
    order_by: NotRequired[OrderBySearchResourcesSortCriteriaOrStr]
