from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeAmazonMacie2DataSourcesApi(str, Enum):
    """The code for an error or issue that prevented Amazon Macie from retrieving and processing information about the
    bucket and the bucket's objects. Possible values are: ACCESS_DENIED - Macie doesn't have permission to retrieve the
    information. For example, the bucket has a restrictive bucket policy and Amazon S3 denied the request.
    BUCKET_COUNT_EXCEEDS_QUOTA - Retrieving and processing the information would exceed the quota for the number of
    buckets that Macie monitors for an account (10,000). If this value is null, Macie was able to retrieve and process
    the information."""

    ACCESS_DENIED = "ACCESS_DENIED"
    BUCKET_COUNT_EXCEEDS_QUOTA = "BUCKET_COUNT_EXCEEDS_QUOTA"

    __str__ = str.__str__


ErrorCodeAmazonMacie2DataSourcesApiOrStr: TypeAlias = Annotated[
    ErrorCodeAmazonMacie2DataSourcesApi | str, open_enum_validator(ErrorCodeAmazonMacie2DataSourcesApi)
]
