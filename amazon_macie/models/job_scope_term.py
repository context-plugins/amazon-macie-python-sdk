from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .simple_scope_term import SimpleScopeTerm, SimpleScopeTermDict
from .tag_scope_term import TagScopeTerm, TagScopeTermDict


class JobScopeTerm(SdkBaseModel):
    simple_scope_term: Optional[SimpleScopeTerm] = Field(default=UNSET, alias="simpleScopeTerm")
    tag_scope_term: Optional[TagScopeTerm] = Field(default=UNSET, alias="tagScopeTerm")


class JobScopeTermDict(TypedDict):
    simple_scope_term: NotRequired[SimpleScopeTermDict]
    tag_scope_term: NotRequired[TagScopeTermDict]
