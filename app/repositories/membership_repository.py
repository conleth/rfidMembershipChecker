from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, Optional

from app.models.membership import Membership, MembershipStatus


class MembershipRepository(ABC):
    @abstractmethod
    def get_by_fob(self, fob_uid: str) -> Optional[Membership]:
        """Return the membership associated with the scanned fob."""


class InMemoryMembershipRepository(MembershipRepository):
    def __init__(self, memberships: Dict[str, Membership] | None = None) -> None:
        self._memberships: Dict[str, Membership] = memberships or {}

    def get_by_fob(self, fob_uid: str) -> Optional[Membership]:
        return self._memberships.get(fob_uid)

    @classmethod
    def with_sample_data(cls, now: Optional[datetime] = None) -> "InMemoryMembershipRepository":
        now = now or datetime.utcnow()
        return cls(
            memberships={
                "04A1B2C3": Membership(
                    fob_uid="04A1B2C3",
                    member_name="Alex Johnson",
                    status=MembershipStatus.ACTIVE,
                    expires_at=now.replace(year=now.year + 1),
                ),
                "04D4E5F6": Membership(
                    fob_uid="04D4E5F6",
                    member_name="Jordan Lee",
                    status=MembershipStatus.SUSPENDED,
                ),
                "04FACE00": Membership(
                    fob_uid="04FACE00",
                    member_name="Riley Ahmad",
                    status=MembershipStatus.ACTIVE,
                    expires_at=now.replace(year=now.year - 1),
                ),
            }
        )
