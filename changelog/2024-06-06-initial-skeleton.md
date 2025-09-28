# 2024-06-06 Initial Skeleton

## Added

- Python project scaffold with domain models, service layer, repository abstraction, and turnstile controller glue code.
- Mock RFID reader that streams UIDs from stdin to exercise the flow without hardware.
- Sample in-memory memberships to demonstrate active/expired/suspended scenarios.
- Pytest suite verifying membership access decisions.
- Project metadata (`pyproject.toml`) and README documenting setup/testing steps.
- CSV-backed membership repository with sample data file and associated tests.

## Changed

- Lowered minimum Python version to 3.10 to align with available interpreter.
- Application bootstrap now prefers the CSV repository when a data file is present or configured via `GYM_MEMBERSHIP_CSV`.
