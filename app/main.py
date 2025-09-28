from __future__ import annotations

import os
import signal
from contextlib import suppress
from pathlib import Path

from app.hardware.mock_reader import MockRFIDReader
from app.repositories import (
    CsvMembershipRepository,
    InMemoryMembershipRepository,
    MembershipRepository,
)
from app.services.membership_service import MembershipService
from app.turnstile_controller import TurnstileController


def build_repository() -> MembershipRepository:
    csv_override = os.environ.get("GYM_MEMBERSHIP_CSV")
    if csv_override:
        return CsvMembershipRepository(csv_override, strict=False, auto_reload=True)

    default_csv = Path(__file__).resolve().parents[1] / "data" / "memberships.csv"
    if default_csv.exists():
        return CsvMembershipRepository(default_csv, strict=False)

    return InMemoryMembershipRepository.with_sample_data()


def build_controller() -> TurnstileController:
    repository = build_repository()
    membership_service = MembershipService(repository)
    reader = MockRFIDReader()
    return TurnstileController(reader=reader, membership_service=membership_service)


def main() -> None:
    controller = build_controller()

    def shutdown_handler(_signo: int, _frame) -> None:  # type: ignore[assignment]
        controller.stop()

    for sig in (signal.SIGINT, signal.SIGTERM):
        with suppress(ValueError):
            signal.signal(sig, shutdown_handler)  # type: ignore[arg-type]

    print("Gym Validity Checker ready. Press Enter with no input to exit.\n")
    controller.start()

    # Block main thread while reader thread works.
    try:
        while True:
            signal.pause()
    except KeyboardInterrupt:
        pass
    finally:
        controller.stop()
        print("\nGoodbye!")


if __name__ == "__main__":
    main()
