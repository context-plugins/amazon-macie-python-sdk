from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classification_export_configuration import (
    ClassificationExportConfiguration,
    ClassificationExportConfigurationDict,
)


class GetClassificationExportConfigurationResponse(SdkBaseModel):
    configuration: Optional[ClassificationExportConfiguration] = UNSET


class GetClassificationExportConfigurationResponseDict(TypedDict):
    configuration: NotRequired[ClassificationExportConfigurationDict]
