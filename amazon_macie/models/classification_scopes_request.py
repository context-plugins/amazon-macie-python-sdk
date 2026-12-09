from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_classification_scope_update import S3ClassificationScopeUpdate, S3ClassificationScopeUpdateDict


class ClassificationScopesRequest(SdkBaseModel):
    s3: Optional[S3ClassificationScopeUpdate] = UNSET


class ClassificationScopesRequestDict(TypedDict):
    s3: NotRequired[S3ClassificationScopeUpdateDict]
