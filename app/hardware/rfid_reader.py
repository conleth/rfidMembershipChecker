from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Callable


class RFIDReader(ABC):
    """Abstract base class for RFID reader hardware integrations."""

    @abstractmethod
    def start_listening(self, on_scan: Callable[[str], None]) -> None:
        """Begin watching for fob scans and invoke callback for each UID."""

    @abstractmethod
    def stop(self) -> None:
        """Stop listening for fob scans and release resources."""
