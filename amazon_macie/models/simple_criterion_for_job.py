from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.comparator_amazon_macie2_jobs_api import ComparatorAmazonMacie2JobsApiOrStr
from .enums.key_amazon_macie2_jobs_api import KeyAmazonMacie2JobsApiOrStr


class SimpleCriterionForJob(SdkBaseModel):
    comparator: Optional[ComparatorAmazonMacie2JobsApiOrStr] = UNSET
    """The operator to use in the condition. Valid values are EQ (equals) and NE (not equals)."""

    key: Optional[KeyAmazonMacie2JobsApiOrStr] = UNSET
    """The property to use in the condition."""

    values: Optional[list[str]] = UNSET
    """An array that lists one or more values to use in the condition. If you specify multiple values, Amazon Macie uses
    OR logic to join the values. Valid values for each supported property (key) are: ACCOUNT_ID - A string that
    represents the unique identifier for the Amazon Web Services account that owns the bucket.
    S3_BUCKET_EFFECTIVE_PERMISSION - A string that represents an enumerated value that Macie defines for the
    BucketPublicAccess.effectivePermission property of a bucket. S3_BUCKET_NAME - A string that represents the name of a
    bucket. S3_BUCKET_SHARED_ACCESS - A string that represents an enu"""


class SimpleCriterionForJobDict(TypedDict):
    comparator: NotRequired[ComparatorAmazonMacie2JobsApiOrStr]
    key: NotRequired[KeyAmazonMacie2JobsApiOrStr]
    values: NotRequired[list[str]]
