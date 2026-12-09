from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cell(SdkBaseModel):
    cell_reference: Optional[str] = Field(default=UNSET, alias="cellReference")
    """The location of the cell, as an absolute cell reference, that contains the sensitive data, for example Sheet2!C5
    for cell C5 on Sheet2 in a Microsoft Excel workbook. This value is null for CSV and TSV files."""

    column: Optional[int] = UNSET
    """The column number of the column that contains the sensitive data. For a Microsoft Excel workbook, this value
    correlates to the alphabetical character(s) for a column identifier, for example: 1 for column A, 2 for column B,
    and so on."""

    column_name: Optional[str] = Field(default=UNSET, alias="columnName")
    """The name of the column that contains the sensitive data, if available."""

    row: Optional[int] = UNSET
    """The row number of the row that contains the sensitive data."""


class CellDict(TypedDict):
    cell_reference: NotRequired[str]
    column: NotRequired[int]
    column_name: NotRequired[str]
    row: NotRequired[int]
