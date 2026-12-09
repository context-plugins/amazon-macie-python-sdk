from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_profile_artifact import ResourceProfileArtifact, ResourceProfileArtifactDict


class ListResourceProfileArtifactsResponse(SdkBaseModel):
    artifacts: Optional[list[ResourceProfileArtifact]] = UNSET
    """An array of objects, one for each of 1-100 S3 objects that Amazon Macie selected for analysis. If Macie has
    analyzed more than 100 objects in the bucket, Macie populates the array based on the value for the
    ResourceProfileArtifact.sensitive field for an object: true (sensitive), followed by false (not sensitive). Macie
    then populates any remaining items in the array with information about objects where the value for the
    ResourceProfileArtifact.classificationResultStatus field is SKIPPED."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The string to use in a subsequent request to get the next page of results in a paginated response. This value is
    null if there are no additional pages."""


class ListResourceProfileArtifactsResponseDict(TypedDict):
    artifacts: NotRequired[list[ResourceProfileArtifactDict]]
    next_token: NotRequired[str]
