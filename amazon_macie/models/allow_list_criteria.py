from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_words_list import S3WordsList, S3WordsListDict


class AllowListCriteria(SdkBaseModel):
    regex: Optional[str] = UNSET
    """The regular expression (regex) that defines the text pattern to ignore. The expression can contain as many as 512
    characters."""

    s3_words_list: Optional[S3WordsList] = Field(default=UNSET, alias="s3WordsList")


class AllowListCriteriaDict(TypedDict):
    regex: NotRequired[str]
    s3_words_list: NotRequired[S3WordsListDict]
