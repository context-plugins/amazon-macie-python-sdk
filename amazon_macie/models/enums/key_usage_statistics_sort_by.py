from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyUsageStatisticsSortBy(str, Enum):
    """The field to sort the results by."""

    ACCOUNT_ID = "accountId"
    TOTAL = "total"
    SERVICE_LIMIT_VALUE = "serviceLimitValue"
    FREE_TRIAL_START_DATE = "freeTrialStartDate"

    __str__ = str.__str__


KeyUsageStatisticsSortByOrStr: TypeAlias = Annotated[
    KeyUsageStatisticsSortBy | str, open_enum_validator(KeyUsageStatisticsSortBy)
]
