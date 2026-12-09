from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Statistics(SdkBaseModel):
    approximate_number_of_objects_to_process: Optional[float] = Field(
        default=UNSET, alias="approximateNumberOfObjectsToProcess"
    )
    """The approximate number of objects that the job has yet to process during its current run."""

    number_of_runs: Optional[float] = Field(default=UNSET, alias="numberOfRuns")
    """The number of times that the job has run."""


class StatisticsDict(TypedDict):
    approximate_number_of_objects_to_process: NotRequired[float]
    number_of_runs: NotRequired[float]
