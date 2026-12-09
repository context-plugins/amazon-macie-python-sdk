from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3ClassificationScopeExclusion(SdkBaseModel):
    bucket_names: list[str] = Field(alias="bucketNames")
    """An array of strings, one for each S3 bucket that is excluded. Each string is the full name of an excluded
    bucket."""


class S3ClassificationScopeExclusionDict(TypedDict):
    bucket_names: list[str]
