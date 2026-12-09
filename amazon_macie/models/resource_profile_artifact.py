from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceProfileArtifact(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the object."""

    classification_result_status: str = Field(alias="classificationResultStatus")
    """The status of the analysis. Possible values are: COMPLETE - Amazon Macie successfully completed its analysis of
    the object. PARTIAL - Macie analyzed only a subset of data in the object. For example, the object is an archive file
    that contains files in an unsupported format. SKIPPED - Macie wasn't able to analyze the object. For example, the
    object is a malformed file."""

    sensitive: Optional[bool] = UNSET
    """Specifies whether Amazon Macie found sensitive data in the object."""


class ResourceProfileArtifactDict(TypedDict):
    arn: str
    classification_result_status: str
    sensitive: NotRequired[bool]
