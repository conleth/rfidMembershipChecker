from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class MembershipStatus(str, Enum):
    ACTIVE = "active"
    SUSPENDED = "suspended"
    CANCELLED = "cancelled"


@dataclass(frozen=True)
class Membership:
    fob_uid: str
    member_name: str
    status: MembershipStatus
    expires_at: Optional[datetime] = None

    def is_active(self, now: Optional[datetime] = None) -> bool:
        """Return True when the membership should be granted access."""
        now = now or datetime.utcnow()
        if self.status is not MembershipStatus.ACTIVE:
            return False
        if self.expires_at is None:
            return True
        return now <= self.expires_at
