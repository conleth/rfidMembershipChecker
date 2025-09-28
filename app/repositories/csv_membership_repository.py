from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional

from app.models.membership import Membership, MembershipStatus
from app.repositories.membership_repository import MembershipRepository


class CsvMembershipRepository(MembershipRepository):
    """Membership repository backed by a CSV file for easy swapping later."""

    def __init__(
        self,
        path: str | Path,
        *,
        strict: bool = True,
        auto_reload: bool = False,
    ) -> None:
        self._path = Path(path)
        self._strict = strict
        self._auto_reload = auto_reload
        self._cache: Dict[str, Membership] | None = None

    def get_by_fob(self, fob_uid: str) -> Optional[Membership]:
        memberships = self._load_memberships()
        return memberships.get(fob_uid)

    def _load_memberships(self) -> Dict[str, Membership]:
        if self._cache is not None and not self._auto_reload:
            return self._cache

        memberships: Dict[str, Membership] = {}
        if not self._path.exists():
            if self._strict:
                raise FileNotFoundError(f"Membership CSV not found: {self._path}")
            return memberships

        with self._path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                membership = self._row_to_membership(row)
                if membership is None:
                    continue
                memberships[membership.fob_uid] = membership

        if not self._auto_reload:
            self._cache = memberships
        return memberships

    def _row_to_membership(self, row: Dict[str, str]) -> Optional[Membership]:
        fob_uid = row.get("fob_uid", "").strip()
        member_name = row.get("member_name", "").strip()
        status_raw = row.get("status", "").strip().lower()
        expires_raw = row.get("expires_at", "").strip()

        if not fob_uid:
            if self._strict:
                raise ValueError("CSV membership row missing 'fob_uid'")
            return None

        try:
            status = MembershipStatus(status_raw)
        except ValueError:
            if self._strict:
                raise ValueError(f"Unknown membership status '{status_raw}' for UID {fob_uid}")
            return None

        expires_at = None
        if expires_raw:
            try:
                expires_at = datetime.fromisoformat(expires_raw)
            except ValueError:
                if self._strict:
                    raise ValueError(
                        f"Invalid datetime '{expires_raw}' for membership {fob_uid}"
                    )
                return None

        return Membership(
            fob_uid=fob_uid,
            member_name=member_name,
            status=status,
            expires_at=expires_at,
        )
