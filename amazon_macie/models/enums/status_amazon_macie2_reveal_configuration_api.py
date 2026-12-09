from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonMacie2RevealConfigurationApi(str, Enum):
    """The status of the configuration for the Amazon Macie account. In a response, possible values are: ENABLED, the
    configuration is currently enabled for the account; and, DISABLED, the configuration is currently disabled for the
    account. In a request, valid values are: ENABLED, enable the configuration for the account; and, DISABLED, disable
    the configuration for the account. If you disable the configuration, you also permanently delete current settings
    that specify how to access affected S3 objects. If your current access method is ASSUME_ROLE, Macie also deletes the
    external ID and role name cu"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAmazonMacie2RevealConfigurationApiOrStr: TypeAlias = Annotated[
    StatusAmazonMacie2RevealConfigurationApi | str, open_enum_validator(StatusAmazonMacie2RevealConfigurationApi)
]
