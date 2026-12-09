from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyAmazonMacie2UsageApi(str, Enum):
    """The field to use in the condition."""

    ACCOUNT_ID = "accountId"
    SERVICE_LIMIT = "serviceLimit"
    FREE_TRIAL_START_DATE = "freeTrialStartDate"
    TOTAL = "total"

    __str__ = str.__str__


KeyAmazonMacie2UsageApiOrStr: TypeAlias = Annotated[
    KeyAmazonMacie2UsageApi | str, open_enum_validator(KeyAmazonMacie2UsageApi)
]
