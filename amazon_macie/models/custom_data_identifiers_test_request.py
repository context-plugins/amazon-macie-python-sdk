from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomDataIdentifiersTestRequest(SdkBaseModel):
    ignore_words: Optional[list[str]] = Field(default=UNSET, alias="ignoreWords")
    """An array that lists specific character sequences (ignore words) to exclude from the results. If the text matched
    by the regular expression contains any string in this array, Amazon Macie ignores it. The array can contain as many
    as 10 ignore words. Each ignore word can contain 4-90 UTF-8 characters. Ignore words are case sensitive."""

    keywords: Optional[list[str]] = UNSET
    """An array that lists specific character sequences (keywords), one of which must precede and be within proximity
    (maximumMatchDistance) of the regular expression to match. The array can contain as many as 50 keywords. Each
    keyword can contain 3-90 UTF-8 characters. Keywords aren't case sensitive."""

    maximum_match_distance: Optional[int] = Field(default=UNSET, alias="maximumMatchDistance")
    """The maximum number of characters that can exist between the end of at least one complete character sequence
    specified by the keywords array and the end of the text that matches the regex pattern. If a complete keyword
    precedes all the text that matches the pattern and the keyword is within the specified distance, Amazon Macie
    includes the result. The distance can be 1-300 characters. The default value is 50."""

    regex: str
    """The regular expression (regex) that defines the pattern to match. The expression can contain as many as 512
    characters."""

    sample_text: str = Field(alias="sampleText")
    """The sample text to inspect by using the custom data identifier. The text can contain as many as 1,000
    characters."""


class CustomDataIdentifiersTestRequestDict(TypedDict):
    ignore_words: NotRequired[list[str]]
    keywords: NotRequired[list[str]]
    maximum_match_distance: NotRequired[int]
    regex: str
    sample_text: str
