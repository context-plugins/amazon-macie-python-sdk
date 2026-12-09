from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_classification_scope import S3ClassificationScope, S3ClassificationScopeDict


class GetClassificationScopeResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier for the classification scope."""

    name: Optional[str] = UNSET
    """The name of the classification scope: automated-sensitive-data-discovery."""

    s3: Optional[S3ClassificationScope] = UNSET


class GetClassificationScopeResponseDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    s3: NotRequired[S3ClassificationScopeDict]
