from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonMacie2UsageApi(str, Enum):
    """The name of the metric. Possible values are: AUTOMATED_OBJECT_MONITORING, to monitor S3 objects for automated
    sensitive data discovery; AUTOMATED_SENSITIVE_DATA_DISCOVERY, to analyze S3 objects for automated sensitive data
    discovery; DATA_INVENTORY_EVALUATION, to monitor S3 buckets; and, SENSITIVE_DATA_DISCOVERY, to run classification
    jobs."""

    DATA_INVENTORY_EVALUATION = "DATA_INVENTORY_EVALUATION"
    SENSITIVE_DATA_DISCOVERY = "SENSITIVE_DATA_DISCOVERY"
    AUTOMATED_SENSITIVE_DATA_DISCOVERY = "AUTOMATED_SENSITIVE_DATA_DISCOVERY"
    AUTOMATED_OBJECT_MONITORING = "AUTOMATED_OBJECT_MONITORING"

    __str__ = str.__str__


TypeAmazonMacie2UsageApiOrStr: TypeAlias = Annotated[
    TypeAmazonMacie2UsageApi | str, open_enum_validator(TypeAmazonMacie2UsageApi)
]
