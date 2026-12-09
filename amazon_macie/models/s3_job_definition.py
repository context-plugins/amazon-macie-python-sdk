from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_bucket_criteria_for_job import S3BucketCriteriaForJob, S3BucketCriteriaForJobDict
from .s3_bucket_definition_for_job import S3BucketDefinitionForJob, S3BucketDefinitionForJobDict
from .scoping import Scoping, ScopingDict


class S3JobDefinition(SdkBaseModel):
    bucket_criteria: Optional[S3BucketCriteriaForJob] = Field(default=UNSET, alias="bucketCriteria")
    bucket_definitions: Optional[list[S3BucketDefinitionForJob]] = Field(default=UNSET, alias="bucketDefinitions")
    """An array of objects, one for each Amazon Web Services account that owns specific S3 buckets to analyze. Each
    object specifies the account ID for an account and one or more buckets to analyze for that account. A job's
    definition can contain a bucketDefinitions array or a bucketCriteria object, not both."""

    scoping: Optional[Scoping] = UNSET


class S3JobDefinitionDict(TypedDict):
    bucket_criteria: NotRequired[S3BucketCriteriaForJobDict]
    bucket_definitions: NotRequired[list[S3BucketDefinitionForJobDict]]
    scoping: NotRequired[ScopingDict]
