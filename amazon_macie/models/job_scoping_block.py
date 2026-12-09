from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_scope_term import JobScopeTerm, JobScopeTermDict


class JobScopingBlock(SdkBaseModel):
    and_: Optional[list[JobScopeTerm]] = Field(default=UNSET, alias="and")
    """An array of conditions, one for each property- or tag-based condition that determines which objects to include or
    exclude from the job. If you specify more than one condition, Amazon Macie uses AND logic to join the conditions."""


class JobScopingBlockDict(TypedDict):
    and_: NotRequired[list[JobScopeTermDict]]
