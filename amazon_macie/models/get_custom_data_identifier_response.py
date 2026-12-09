from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .severity_level import SeverityLevel, SeverityLevelDict


class GetCustomDataIdentifierResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the custom data identifier."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time, in UTC and extended ISO 8601 format, when the custom data identifier was created."""

    deleted: Optional[bool] = UNSET
    """Specifies whether the custom data identifier was deleted. If you delete a custom data identifier, Amazon Macie
    doesn't delete it permanently. Instead, it soft deletes the identifier."""

    description: Optional[str] = UNSET
    """The custom description of the custom data identifier."""

    id: Optional[str] = UNSET
    """The unique identifier for the custom data identifier."""

    ignore_words: Optional[list[str]] = Field(default=UNSET, alias="ignoreWords")
    """An array that lists specific character sequences (ignore words) to exclude from the results. If the text matched
    by the regular expression contains any string in this array, Amazon Macie ignores it. Ignore words are case
    sensitive."""

    keywords: Optional[list[str]] = UNSET
    """An array that lists specific character sequences (keywords), one of which must precede and be within proximity
    (maximumMatchDistance) of the regular expression to match. Keywords aren't case sensitive."""

    maximum_match_distance: Optional[int] = Field(default=UNSET, alias="maximumMatchDistance")
    """The maximum number of characters that can exist between the end of at least one complete character sequence
    specified by the keywords array and the end of the text that matches the regex pattern. If a complete keyword
    precedes all the text that matches the pattern and the keyword is within the specified distance, Amazon Macie
    includes the result. Otherwise, Macie excludes the result."""

    name: Optional[str] = UNSET
    """The custom name of the custom data identifier."""

    regex: Optional[str] = UNSET
    """The regular expression (regex) that defines the pattern to match."""

    severity_levels: Optional[list[SeverityLevel]] = Field(default=UNSET, alias="severityLevels")
    """Specifies the severity that's assigned to findings that the custom data identifier produces, based on the number
    of occurrences of text that match the custom data identifier's detection criteria. By default, Amazon Macie creates
    findings for S3 objects that contain at least one occurrence of text that matches the detection criteria, and Macie
    assigns the MEDIUM severity to those findings."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key-value pairs that identifies the tags (keys and values) that are associated with the custom data
    identifier."""


class GetCustomDataIdentifierResponseDict(TypedDict):
    arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    deleted: NotRequired[bool]
    description: NotRequired[str]
    id: NotRequired[str]
    ignore_words: NotRequired[list[str]]
    keywords: NotRequired[list[str]]
    maximum_match_distance: NotRequired[int]
    name: NotRequired[str]
    regex: NotRequired[str]
    severity_levels: NotRequired[list[SeverityLevelDict]]
    tags: NotRequired[dict[str, str]]
