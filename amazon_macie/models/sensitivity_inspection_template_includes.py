from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SensitivityInspectionTemplateIncludes(SdkBaseModel):
    allow_list_ids: Optional[list[str]] = Field(default=UNSET, alias="allowListIds")
    """An array of unique identifiers, one for each allow list to include."""

    custom_data_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="customDataIdentifierIds")
    """An array of unique identifiers, one for each custom data identifier to include."""

    managed_data_identifier_ids: Optional[list[str]] = Field(default=UNSET, alias="managedDataIdentifierIds")
    """An array of unique identifiers, one for each managed data identifier to include. Amazon Macie uses these managed
    data identifiers in addition to managed data identifiers that are subsequently released and recommended for
    automated sensitive data discovery. To retrieve a list of valid values for the managed data identifiers that are
    currently available, use the ListManagedDataIdentifiers operation."""


class SensitivityInspectionTemplateIncludesDict(TypedDict):
    allow_list_ids: NotRequired[list[str]]
    custom_data_identifier_ids: NotRequired[list[str]]
    managed_data_identifier_ids: NotRequired[list[str]]
