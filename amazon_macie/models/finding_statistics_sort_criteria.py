from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_name_amazon_macie2_findings_api import AttributeNameAmazonMacie2FindingsApiOrStr
from .enums.order_by_search_resources_sort_criteria import OrderBySearchResourcesSortCriteriaOrStr


class FindingStatisticsSortCriteria(SdkBaseModel):
    attribute_name: Optional[AttributeNameAmazonMacie2FindingsApiOrStr] = Field(default=UNSET, alias="attributeName")
    """The grouping to sort the results by. Valid values are: count, sort the results by the number of findings in each
    group of results; and, groupKey, sort the results by the name of each group of results."""

    order_by: Optional[OrderBySearchResourcesSortCriteriaOrStr] = Field(default=UNSET, alias="orderBy")
    """The sort order to apply to the results, based on the value for the property specified by the attributeName
    property. Valid values are: ASC, sort the results in ascending order; and, DESC, sort the results in descending
    order."""


class FindingStatisticsSortCriteriaDict(TypedDict):
    attribute_name: NotRequired[AttributeNameAmazonMacie2FindingsApiOrStr]
    order_by: NotRequired[OrderBySearchResourcesSortCriteriaOrStr]
