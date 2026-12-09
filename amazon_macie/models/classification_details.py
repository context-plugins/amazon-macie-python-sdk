from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .classification_result import ClassificationResult, ClassificationResultDict
from .enums.origin_type import OriginTypeOrStr


class ClassificationDetails(SdkBaseModel):
    detailed_results_location: Optional[str] = Field(default=UNSET, alias="detailedResultsLocation")
    """The path to the folder or file in Amazon S3 that contains the corresponding sensitive data discovery result for
    the finding. If a finding applies to a large archive or compressed file, this value is the path to a folder.
    Otherwise, this value is the path to a file."""

    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The Amazon Resource Name (ARN) of the classification job that produced the finding. This value is null if the
    origin of the finding (originType) is AUTOMATED_SENSITIVE_DATA_DISCOVERY."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier for the classification job that produced the finding. This value is null if the origin of
    the finding (originType) is AUTOMATED_SENSITIVE_DATA_DISCOVERY."""

    origin_type: Optional[OriginTypeOrStr] = Field(default=UNSET, alias="originType")
    """Specifies how Amazon Macie found the sensitive data that produced the finding. Possible values are:
    SENSITIVE_DATA_DISCOVERY_JOB, for a classification job; and, AUTOMATED_SENSITIVE_DATA_DISCOVERY, for automated
    sensitive data discovery."""

    result: Optional[ClassificationResult] = UNSET


class ClassificationDetailsDict(TypedDict):
    detailed_results_location: NotRequired[str]
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    origin_type: NotRequired[OriginTypeOrStr]
    result: NotRequired[ClassificationResultDict]
