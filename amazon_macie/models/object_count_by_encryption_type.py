from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ObjectCountByEncryptionType(SdkBaseModel):
    customer_managed: Optional[int] = Field(default=UNSET, alias="customerManaged")
    """The total number of objects that are encrypted with customer-provided keys. The objects use server-side
    encryption with customer-provided keys (SSE-C)."""

    kms_managed: Optional[int] = Field(default=UNSET, alias="kmsManaged")
    """The total number of objects that are encrypted with KMS keys, either Amazon Web Services managed keys or customer
    managed keys. The objects use dual-layer server-side encryption or server-side encryption with KMS keys (DSSE-KMS or
    SSE-KMS)."""

    s3_managed: Optional[int] = Field(default=UNSET, alias="s3Managed")
    """The total number of objects that are encrypted with Amazon S3 managed keys. The objects use server-side
    encryption with Amazon S3 managed keys (SSE-S3)."""

    unencrypted: Optional[int] = UNSET
    """The total number of objects that use client-side encryption or aren't encrypted."""

    unknown: Optional[int] = UNSET
    """The total number of objects that Amazon Macie doesn't have current encryption metadata for. Macie can't provide
    current data about the encryption settings for these objects."""


class ObjectCountByEncryptionTypeDict(TypedDict):
    customer_managed: NotRequired[int]
    kms_managed: NotRequired[int]
    s3_managed: NotRequired[int]
    unencrypted: NotRequired[int]
    unknown: NotRequired[int]
