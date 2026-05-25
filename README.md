# MTX Configuration Validator

## Overview

This project is a small Python command-line utility that reads configuration records from a JSON file and validates each record against a set of rules. It prints a pass/fail report for each configuration record and includes failure reasons when a record does not meet the rules.

## Validation Rules

The validator checks each configuration record using these rules:

1. `id` must not be empty.
2. `environment` must be one of `dev`, `staging`, or `prod`.
3. `version` must follow the `major.minor.patch` format, such as `1.2.0`.
4. If `enabled` is `true`, `description` must not be empty.

## How to Run

Prerequisite: Python 3.10 or later.

Install test dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Run the validator with the included `configs.json` file:

```bash
python3 validate.py
```

Run the validator with a custom JSON file:

```bash
python3 validate.py path/to/configs.json
```

The validator exits with status code `1` when any records fail validation.

## How to Run Tests

```bash
python3 -m pytest
```

## Sample Output

```text
Configuration Validation Report
===============================

cfg-001: PASS

cfg-002: PASS

cfg-003: PASS

cfg-004: FAIL
  - environment must be one of: dev, staging, prod

cfg-005: FAIL
  - version must use major.minor.patch format

cfg-006: FAIL
  - description must not be empty when enabled is true

record-7: FAIL
  - id must not be empty

cfg-008: FAIL
  - environment must be one of: dev, staging, prod
  - version must use major.minor.patch format
  - description must not be empty when enabled is true

Summary: 3 passed, 5 failed
```

## Known Limitations

- This tool validates local JSON files only.
- It does not include a web UI, database, cloud deployment, or external integrations.
- It uses a simple version format check rather than full semantic versioning validation.
- It reports validation results in the terminal and does not write reports to files.

## Hours Spent

Approximately 2.5 hours.
