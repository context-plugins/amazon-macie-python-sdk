from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code import CodeOrStr


class AllowListStatus(SdkBaseModel):
    code: CodeOrStr
    """The current status of the allow list. If the list's criteria specify a regular expression (regex), this value is
    typically OK. Amazon Macie can compile the expression. If the list's criteria specify an S3 object, possible values
    are: OK - Macie can retrieve and parse the contents of the object. S3_OBJECT_ACCESS_DENIED - Macie isn't allowed to
    access the object or the object is encrypted with a customer managed KMS key that Macie isn't allowed to use. Check
    the bucket policy and other permissions settings for the bucket and the object. If the object is encrypted, also
    ensure that it's encrypted"""

    description: Optional[str] = UNSET
    """A brief description of the status of the allow list. Amazon Macie uses this value to provide additional
    information about an error that occurred when Macie tried to access and use the list's criteria."""


class AllowListStatusDict(TypedDict):
    code: CodeOrStr
    description: NotRequired[str]
