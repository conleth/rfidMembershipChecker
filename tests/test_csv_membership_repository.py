from __future__ import annotations

from pathlib import Path

import pytest

from app.repositories.csv_membership_repository import CsvMembershipRepository


def write_csv(path: Path, rows: list[tuple[str, str, str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write("fob_uid,member_name,status,expires_at\n")
        for fob_uid, member_name, status, expires in rows:
            handle.write(f"{fob_uid},{member_name},{status},{expires}\n")


def test_reads_memberships_from_csv(tmp_path: Path) -> None:
    csv_path = tmp_path / "memberships.csv"
    write_csv(
        csv_path,
        [
            ("111", "Taylor", "active", "2030-01-01T00:00:00"),
            ("222", "Dana", "suspended", ""),
        ],
    )

    repo = CsvMembershipRepository(csv_path)

    membership = repo.get_by_fob("111")

    assert membership is not None
    assert membership.member_name == "Taylor"
    assert membership.expires_at.year == 2030

    assert repo.get_by_fob("missing") is None


def test_skips_invalid_rows_when_not_strict(tmp_path: Path) -> None:
    csv_path = tmp_path / "memberships.csv"
    write_csv(
        csv_path,
        [
            ("111", "Taylor", "invalid-status", ""),
        ],
    )

    repo = CsvMembershipRepository(csv_path, strict=False)

    assert repo.get_by_fob("111") is None


def test_raises_when_missing_file_in_strict_mode(tmp_path: Path) -> None:
    csv_path = tmp_path / "does-not-exist.csv"
    repo = CsvMembershipRepository(csv_path)

    with pytest.raises(FileNotFoundError):
        repo.get_by_fob("123")
