from __future__ import annotations

import threading
from typing import Callable

from app.hardware.rfid_reader import RFIDReader


class MockRFIDReader(RFIDReader):
    """Reads fob UIDs from stdin for quick manual testing."""

    def __init__(self) -> None:
        self._active = False
        self._thread: threading.Thread | None = None

    def start_listening(self, on_scan: Callable[[str], None]) -> None:
        if self._active:
            return
        self._active = True
        self._thread = threading.Thread(target=self._read_loop, args=(on_scan,), daemon=True)
        self._thread.start()

    def stop(self) -> None:
        thread = self._thread
        self._active = False
        if thread and thread is not threading.current_thread():
            thread.join(timeout=0.5)
        self._thread = None

    def _read_loop(self, on_scan: Callable[[str], None]) -> None:
        while self._active:
            try:
                raw = input("Scan fob UID (or blank to exit): ").strip()
            except EOFError:
                break
            if not raw:
                self._active = False
                break
            on_scan(raw)
        self._active = False
