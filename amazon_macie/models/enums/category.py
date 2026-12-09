from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category(str, Enum):
    """The category of sensitive data that was detected. For example: CREDENTIALS, for credentials data such as private
    keys or Amazon Web Services secret access keys; FINANCIAL_INFORMATION, for financial data such as credit card
    numbers; or, PERSONAL_INFORMATION, for personal health information, such as health insurance identification numbers,
    or personally identifiable information, such as passport numbers."""

    FINANCIAL_INFORMATION = "FINANCIAL_INFORMATION"
    PERSONAL_INFORMATION = "PERSONAL_INFORMATION"
    CREDENTIALS = "CREDENTIALS"
    CUSTOM_IDENTIFIER = "CUSTOM_IDENTIFIER"

    __str__ = str.__str__


CategoryOrStr: TypeAlias = Annotated[Category | str, open_enum_validator(Category)]
