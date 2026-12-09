from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccessDeniedException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The explanation of the error that occurred."""


class AccessDeniedExceptionDict(TypedDict):
    message: NotRequired[str]
