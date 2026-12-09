from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_classification_scope_exclusion_update import (
    S3ClassificationScopeExclusionUpdate,
    S3ClassificationScopeExclusionUpdateDict,
)


class S3ClassificationScopeUpdate(SdkBaseModel):
    excludes: S3ClassificationScopeExclusionUpdate


class S3ClassificationScopeUpdateDict(TypedDict):
    excludes: S3ClassificationScopeExclusionUpdateDict
