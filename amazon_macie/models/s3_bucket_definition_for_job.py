from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3BucketDefinitionForJob(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The unique identifier for the Amazon Web Services account that owns the buckets."""

    buckets: list[str]
    """An array that lists the names of the buckets."""


class S3BucketDefinitionForJobDict(TypedDict):
    account_id: str
    buckets: list[str]
