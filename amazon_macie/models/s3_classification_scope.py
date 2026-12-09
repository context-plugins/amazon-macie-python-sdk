from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_classification_scope_exclusion import S3ClassificationScopeExclusion, S3ClassificationScopeExclusionDict


class S3ClassificationScope(SdkBaseModel):
    excludes: S3ClassificationScopeExclusion


class S3ClassificationScopeDict(TypedDict):
    excludes: S3ClassificationScopeExclusionDict
