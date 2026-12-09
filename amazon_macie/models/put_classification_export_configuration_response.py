from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classification_export_configuration import (
    ClassificationExportConfiguration,
    ClassificationExportConfigurationDict,
)


class PutClassificationExportConfigurationResponse(SdkBaseModel):
    configuration: Optional[ClassificationExportConfiguration] = UNSET


class PutClassificationExportConfigurationResponseDict(TypedDict):
    configuration: NotRequired[ClassificationExportConfigurationDict]
