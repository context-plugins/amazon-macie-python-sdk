from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_macie2_jobs_api import CodeAmazonMacie2JobsApiOrStr


class LastRunErrorStatus(SdkBaseModel):
    code: Optional[CodeAmazonMacie2JobsApiOrStr] = UNSET
    """Specifies whether any account- or bucket-level access errors occurred when the job ran. For a recurring job, this
    value indicates the error status of the job's most recent run. Possible values are: ERROR - One or more errors
    occurred. Amazon Macie didn't process all the data specified for the job. NONE - No errors occurred. Macie processed
    all the data specified for the job."""


class LastRunErrorStatusDict(TypedDict):
    code: NotRequired[CodeAmazonMacie2JobsApiOrStr]
