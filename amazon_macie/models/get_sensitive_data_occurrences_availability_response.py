from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_macie2_findings_api import CodeAmazonMacie2FindingsApiOrStr
from .enums.reason import ReasonOrStr


class GetSensitiveDataOccurrencesAvailabilityResponse(SdkBaseModel):
    code: Optional[CodeAmazonMacie2FindingsApiOrStr] = UNSET
    """Specifies whether occurrences of sensitive data can be retrieved for the finding. Possible values are: AVAILABLE,
    the sensitive data can be retrieved; and, UNAVAILABLE, the sensitive data can't be retrieved. If this value is
    UNAVAILABLE, the reasons array indicates why the data can't be retrieved."""

    reasons: Optional[list[ReasonOrStr]] = UNSET
    """Specifies why occurrences of sensitive data can't be retrieved for the finding. Possible values are:
    ACCOUNT_NOT_IN_ORGANIZATION - The affected account isn't currently part of your organization. Or the account is part
    of your organization but Macie isn't currently enabled for the account. You're not allowed to access the affected S3
    object by using Macie. INVALID_CLASSIFICATION_RESULT - There isn't a corresponding sensitive data discovery result
    for the finding. Or the corresponding sensitive data discovery result isn't available in the current Amazon Web
    Services Region, is malformed or corru"""


class GetSensitiveDataOccurrencesAvailabilityResponseDict(TypedDict):
    code: NotRequired[CodeAmazonMacie2FindingsApiOrStr]
    reasons: NotRequired[list[ReasonOrStr]]
