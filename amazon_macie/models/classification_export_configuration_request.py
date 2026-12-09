from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .classification_export_configuration import (
    ClassificationExportConfiguration,
    ClassificationExportConfigurationDict,
)


class ClassificationExportConfigurationRequest(SdkBaseModel):
    configuration: ClassificationExportConfiguration


class ClassificationExportConfigurationRequestDict(TypedDict):
    configuration: ClassificationExportConfigurationDict
