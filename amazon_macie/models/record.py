from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Record(SdkBaseModel):
    json_path: Optional[str] = Field(default=UNSET, alias="jsonPath")
    """The path, as a JSONPath expression, to the sensitive data. For an Avro object container or Parquet file, this is
    the path to the field in the record (recordIndex) that contains the data. For a JSON or JSON Lines file, this is the
    path to the field or array that contains the data. If the data is a value in an array, the path also indicates which
    value contains the data. If Amazon Macie detects sensitive data in the name of any element in the path, Macie omits
    this field. If the name of an element exceeds 240 characters, Macie truncates the name by removing characters from
    the beginning of the n"""

    record_index: Optional[int] = Field(default=UNSET, alias="recordIndex")
    """For an Avro object container or Parquet file, the record index, starting from 0, for the record that contains the
    sensitive data. For a JSON Lines file, the line index, starting from 0, for the line that contains the sensitive
    data. This value is always 0 for JSON files."""


class RecordDict(TypedDict):
    json_path: NotRequired[str]
    record_index: NotRequired[int]
