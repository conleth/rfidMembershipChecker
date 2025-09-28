# Gym Validity Checker

Prototype RFID-enabled membership validation service for gym turnstiles. The focus is a pragmatic, testable foundation that can mature toward production hardware integrations.

## Why Python

- Rich hardware ecosystem and libraries for serial/RFID integration.
- Strong async/threading support for IO-bound readers.
- Rapid prototyping with dataclasses and typing for clarity.

## Project Layout

- `app/models`: Domain objects (`Membership`, `AccessDecision`).
- `app/repositories`: Data access abstraction, in-memory stub, and CSV-backed implementation.
- `app/services`: Core business logic for deciding access.
- `app/hardware`: Interfaces for RFID readers plus a mock stdin reader.
- `app/main.py`: Bootstrap wiring the components together.
- `data/memberships.csv`: Default membership backing store for the CSV repository.
- `tests`: Pytest-based unit coverage for critical decision paths.
- `changelog`: Human-readable log of modifications.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
python -m app.main
```

Scan fob UIDs via stdin (e.g. `04A1B2C3`). Blank line exits.

## Membership Data Sources

The application looks for a CSV file at `data/memberships.csv` and falls back to demo data if the file is absent. Override the location by setting `GYM_MEMBERSHIP_CSV` before starting the app:

```bash
export GYM_MEMBERSHIP_CSV=/path/to/your/memberships.csv
python -m app.main
```

### CSV Format

```
fob_uid,member_name,status,expires_at
04A1B2C3,Alex Johnson,active,2030-01-01T00:00:00
```

- `status` accepts `active`, `suspended`, or `cancelled`.
- `expires_at` may be blank (membership never expires) or an ISO-8601 timestamp.

## Testing

```bash
pytest
```

## Next Steps

- Replace `MockRFIDReader` with a serial/NFC reader integration.
- Persist memberships via SQLite or another datastore for local deployments.
- Connect to a turnstile actuator output or access control API.
