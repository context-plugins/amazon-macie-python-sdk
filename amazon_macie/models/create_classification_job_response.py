from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateClassificationJobResponse(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The Amazon Resource Name (ARN) of the job."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier for the job."""


class CreateClassificationJobResponseDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
