from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceStatistics(SdkBaseModel):
    total_bytes_classified: Optional[int] = Field(default=UNSET, alias="totalBytesClassified")
    """The total amount of data, in bytes, that Amazon Macie has analyzed in the bucket."""

    total_detections: Optional[int] = Field(default=UNSET, alias="totalDetections")
    """The total number of occurrences of sensitive data that Amazon Macie has found in the bucket's objects. This
    includes occurrences that are currently suppressed by the sensitivity scoring settings for the bucket
    (totalDetectionsSuppressed)."""

    total_detections_suppressed: Optional[int] = Field(default=UNSET, alias="totalDetectionsSuppressed")
    """The total number of occurrences of sensitive data that are currently suppressed by the sensitivity scoring
    settings for the bucket. These represent occurrences of sensitive data that Amazon Macie found in the bucket's
    objects, but the occurrences were manually suppressed. By default, suppressed occurrences are excluded from the
    bucket's sensitivity score."""

    total_items_classified: Optional[int] = Field(default=UNSET, alias="totalItemsClassified")
    """The total number of objects that Amazon Macie has analyzed in the bucket."""

    total_items_sensitive: Optional[int] = Field(default=UNSET, alias="totalItemsSensitive")
    """The total number of the bucket's objects that Amazon Macie has found sensitive data in."""

    total_items_skipped: Optional[int] = Field(default=UNSET, alias="totalItemsSkipped")
    """The total number of objects that Amazon Macie wasn't able to analyze in the bucket due to an object-level issue
    or error. For example, an object is a malformed file. This value includes objects that Macie wasn't able to analyze
    for reasons reported by other statistics in the ResourceStatistics object."""

    total_items_skipped_invalid_encryption: Optional[int] = Field(
        default=UNSET, alias="totalItemsSkippedInvalidEncryption"
    )
    """The total number of objects that Amazon Macie wasn't able to analyze in the bucket because the objects are
    encrypted with a key that Macie can't access. The objects use server-side encryption with customer-provided keys
    (SSE-C)."""

    total_items_skipped_invalid_kms: Optional[int] = Field(default=UNSET, alias="totalItemsSkippedInvalidKms")
    """The total number of objects that Amazon Macie wasn't able to analyze in the bucket because the objects are
    encrypted with KMS keys that were disabled, are scheduled for deletion, or were deleted."""

    total_items_skipped_permission_denied: Optional[int] = Field(
        default=UNSET, alias="totalItemsSkippedPermissionDenied"
    )
    """The total number of objects that Amazon Macie wasn't able to analyze in the bucket due to the permissions
    settings for the objects or the permissions settings for the keys that were used to encrypt the objects."""


class ResourceStatisticsDict(TypedDict):
    total_bytes_classified: NotRequired[int]
    total_detections: NotRequired[int]
    total_detections_suppressed: NotRequired[int]
    total_items_classified: NotRequired[int]
    total_items_sensitive: NotRequired[int]
    total_items_skipped: NotRequired[int]
    total_items_skipped_invalid_encryption: NotRequired[int]
    total_items_skipped_invalid_kms: NotRequired[int]
    total_items_skipped_permission_denied: NotRequired[int]
