from __future__ import annotations

from datetime import datetime

from app.models.access_decision import AccessDecision
from app.repositories.membership_repository import MembershipRepository


class MembershipService:
    def __init__(self, repository: MembershipRepository) -> None:
        self._repository = repository

    def evaluate_access(self, fob_uid: str, now: datetime | None = None) -> AccessDecision:
        membership = self._repository.get_by_fob(fob_uid)
        if membership is None:
            return AccessDecision(granted=False, reason="Fob is not recognized.")

        if not membership.is_active(now):
            return AccessDecision(
                granted=False,
                reason="Membership is not active.",
                member_name=membership.member_name,
            )

        return AccessDecision(
            granted=True,
            reason="Access granted.",
            member_name=membership.member_name,
        )
