from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_name import AttributeNameOrStr
from .enums.order_by_search_resources_sort_criteria import OrderBySearchResourcesSortCriteriaOrStr


class SearchResourcesSortCriteria(SdkBaseModel):
    attribute_name: Optional[AttributeNameOrStr] = Field(default=UNSET, alias="attributeName")
    """The property to sort the results by."""

    order_by: Optional[OrderBySearchResourcesSortCriteriaOrStr] = Field(default=UNSET, alias="orderBy")
    """The sort order to apply to the results, based on the value for the property specified by the attributeName
    property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending
    order."""


class SearchResourcesSortCriteriaDict(TypedDict):
    attribute_name: NotRequired[AttributeNameOrStr]
    order_by: NotRequired[OrderBySearchResourcesSortCriteriaOrStr]
