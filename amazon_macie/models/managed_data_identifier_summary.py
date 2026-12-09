from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.category_amazon_macie2_managed_data_identifiers_api import (
    CategoryAmazonMacie2ManagedDataIdentifiersApiOrStr,
)


class ManagedDataIdentifierSummary(SdkBaseModel):
    category: Optional[CategoryAmazonMacie2ManagedDataIdentifiersApiOrStr] = UNSET
    """The category of sensitive data that the managed data identifier detects: CREDENTIALS, for credentials data such
    as private keys or Amazon Web Services secret access keys; FINANCIAL_INFORMATION, for financial data such as credit
    card numbers; or, PERSONAL_INFORMATION, for personal health information, such as health insurance identification
    numbers, or personally identifiable information, such as passport numbers."""

    id: Optional[str] = UNSET
    """The unique identifier for the managed data identifier. This is a string that describes the type of sensitive data
    that the managed data identifier detects. For example: OPENSSH_PRIVATE_KEY for OpenSSH private keys,
    CREDIT_CARD_NUMBER for credit card numbers, or USA_PASSPORT_NUMBER for US passport numbers."""


class ManagedDataIdentifierSummaryDict(TypedDict):
    category: NotRequired[CategoryAmazonMacie2ManagedDataIdentifiersApiOrStr]
    id: NotRequired[str]
