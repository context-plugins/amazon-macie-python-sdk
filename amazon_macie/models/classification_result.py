from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classification_result_status import ClassificationResultStatus, ClassificationResultStatusDict
from .custom_data_identifiers import CustomDataIdentifiers, CustomDataIdentifiersDict
from .sensitive_data_item import SensitiveDataItem, SensitiveDataItemDict


class ClassificationResult(SdkBaseModel):
    additional_occurrences: Optional[bool] = Field(default=UNSET, alias="additionalOccurrences")
    """Specifies whether Amazon Macie detected additional occurrences of sensitive data in the S3 object. A finding
    includes location data for a maximum of 15 occurrences of sensitive data. This value can help you determine whether
    to investigate additional occurrences of sensitive data in an object. You can do this by referring to the
    corresponding sensitive data discovery result for the finding (classificationDetails.detailedResultsLocation)."""

    custom_data_identifiers: Optional[CustomDataIdentifiers] = Field(default=UNSET, alias="customDataIdentifiers")
    mime_type: Optional[str] = Field(default=UNSET, alias="mimeType")
    """The type of content, as a MIME type, that the finding applies to. For example, application/gzip, for a GNU Gzip
    compressed archive file, or application/pdf, for an Adobe Portable Document Format file."""

    sensitive_data: Optional[list[SensitiveDataItem]] = Field(default=UNSET, alias="sensitiveData")
    """The category, types, and number of occurrences of the sensitive data that produced the finding."""

    size_classified: Optional[int] = Field(default=UNSET, alias="sizeClassified")
    """The total size, in bytes, of the data that the finding applies to."""

    status: Optional[ClassificationResultStatus] = UNSET


class ClassificationResultDict(TypedDict):
    additional_occurrences: NotRequired[bool]
    custom_data_identifiers: NotRequired[CustomDataIdentifiersDict]
    mime_type: NotRequired[str]
    sensitive_data: NotRequired[list[SensitiveDataItemDict]]
    size_classified: NotRequired[int]
    status: NotRequired[ClassificationResultStatusDict]
