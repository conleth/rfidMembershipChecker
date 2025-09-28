from __future__ import annotations

from datetime import datetime, timedelta

from app.models.membership import Membership, MembershipStatus
from app.repositories.membership_repository import InMemoryMembershipRepository
from app.services.membership_service import MembershipService


def test_grants_access_for_active_membership() -> None:
    now = datetime.utcnow()
    membership = Membership(
        fob_uid="123",
        member_name="Casey",
        status=MembershipStatus.ACTIVE,
        expires_at=now + timedelta(days=1),
    )
    repo = InMemoryMembershipRepository({"123": membership})
    service = MembershipService(repo)

    decision = service.evaluate_access("123", now)

    assert decision.granted is True
    assert decision.member_name == "Casey"


def test_denies_when_membership_missing() -> None:
    repo = InMemoryMembershipRepository({})
    service = MembershipService(repo)

    decision = service.evaluate_access("missing")

    assert decision.granted is False
    assert decision.member_name is None


def test_denies_when_membership_inactive() -> None:
    membership = Membership(
        fob_uid="123",
        member_name="Casey",
        status=MembershipStatus.SUSPENDED,
    )
    repo = InMemoryMembershipRepository({"123": membership})
    service = MembershipService(repo)

    decision = service.evaluate_access("123")

    assert decision.granted is False
    assert decision.member_name == "Casey"
