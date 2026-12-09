from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClassificationResultStatus(SdkBaseModel):
    code: Optional[str] = UNSET
    """The status of the finding. Possible values are: COMPLETE - Amazon Macie successfully completed its analysis of
    the S3 object that the finding applies to. PARTIAL - Macie analyzed only a subset of the data in the S3 object that
    the finding applies to. For example, the object is an archive file that contains files in an unsupported format.
    SKIPPED - Macie wasn't able to analyze the S3 object that the finding applies to. For example, the object is a file
    that uses an unsupported format."""

    reason: Optional[str] = UNSET
    """A brief description of the status of the finding. This value is null if the status (code) of the finding is
    COMPLETE. Amazon Macie uses this value to notify you of any errors, warnings, or considerations that might impact
    your analysis of the finding and the affected S3 object. Possible values are: ARCHIVE_CONTAINS_UNPROCESSED_FILES -
    The object is an archive file and Macie extracted and analyzed only some or none of the files in the archive. To
    determine which files Macie analyzed, if any, refer to the corresponding sensitive data discovery result for the
    finding (classificationDetails.detail"""


class ClassificationResultStatusDict(TypedDict):
    code: NotRequired[str]
    reason: NotRequired[str]
