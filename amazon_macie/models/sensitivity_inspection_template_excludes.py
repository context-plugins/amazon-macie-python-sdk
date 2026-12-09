from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SensitivityInspectionTemplateExcludes(SdkBaseModel):
    managed_data_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="managedDataIdentifierIds")
    """An array of unique identifiers, one for each managed data identifier to exclude. To retrieve a list of valid
    values, use the ListManagedDataIdentifiers operation."""


class SensitivityInspectionTemplateExcludesDict(TypedDict):
    managed_data_identifier_ids: NotRequired[list[str]]
