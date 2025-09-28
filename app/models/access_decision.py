from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class AccessDecision:
    granted: bool
    reason: str
    member_name: Optional[str] = None
