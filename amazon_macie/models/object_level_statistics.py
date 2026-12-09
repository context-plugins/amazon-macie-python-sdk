from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ObjectLevelStatistics(SdkBaseModel):
    file_type: Optional[int] = Field(default=UNSET, alias="fileType")
    """The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects don't
    have a file name extension for a supported file or storage format."""

    storage_class: Optional[int] = Field(default=UNSET, alias="storageClass")
    """The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects use an
    unsupported storage class."""

    total: Optional[int] = UNSET
    """The total storage size (in bytes) or number of objects that Amazon Macie can't analyze because the objects use an
    unsupported storage class or don't have a file name extension for a supported file or storage format."""


class ObjectLevelStatisticsDict(TypedDict):
    file_type: NotRequired[int]
    storage_class: NotRequired[int]
    total: NotRequired[int]
