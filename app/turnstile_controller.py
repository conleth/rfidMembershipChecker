from __future__ import annotations

from typing import Callable

from app.hardware.rfid_reader import RFIDReader
from app.models.access_decision import AccessDecision
from app.services.membership_service import MembershipService


class TurnstileController:
    """Coordinates RFID scans and membership validation."""

    def __init__(self, reader: RFIDReader, membership_service: MembershipService) -> None:
        self._reader = reader
        self._membership_service = membership_service

    def start(self) -> None:
        """Begin listening for scans and processing access decisions."""
        self._reader.start_listening(self._on_scan)

    def stop(self) -> None:
        self._reader.stop()

    def _on_scan(self, fob_uid: str) -> None:
        decision = self._membership_service.evaluate_access(fob_uid)
        self._handle_decision(decision)

    def _handle_decision(self, decision: AccessDecision) -> None:
        if decision.granted:
            message = f"Access granted to {decision.member_name}."
        else:
            who = f" for {decision.member_name}" if decision.member_name else ""
            message = f"Access denied{who}: {decision.reason}"
        print(message)
