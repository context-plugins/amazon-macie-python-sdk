from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class S3WordsList(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """The full name of the S3 bucket that contains the object."""

    object_key: str = Field(alias="objectKey")
    """The full name (key) of the object."""


class S3WordsListDict(TypedDict):
    bucket_name: str
    object_key: str
