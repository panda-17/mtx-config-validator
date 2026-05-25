"""Validate configuration records from a JSON file."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


ALLOWED_ENVIRONMENTS = {"dev", "staging", "prod"}
VERSION_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")
DEFAULT_CONFIG_PATH = Path(__file__).with_name("configs.json")


def validate_config(config: dict[str, Any]) -> list[str]:
    """Return a list of validation errors for one configuration record."""
    errors: list[str] = []

    config_id = config.get("id")
    if config_id is None or str(config_id).strip() == "":
        errors.append("id must not be empty")

    environment = config.get("environment")
    if environment not in ALLOWED_ENVIRONMENTS:
        errors.append("environment must be one of: dev, staging, prod")

    version = config.get("version")
    if not isinstance(version, str) or not VERSION_PATTERN.match(version):
        errors.append("version must use major.minor.patch format")

    enabled = config.get("enabled")
    description = config.get("description")
    if enabled is True and (
        not isinstance(description, str) or description.strip() == ""
    ):
        errors.append("description must not be empty when enabled is true")

    return errors


def load_configs(path: Path) -> list[dict[str, Any]]:
    """Load configuration records from a JSON file."""
    with path.open(encoding="utf-8") as config_file:
        data = json.load(config_file)

    if not isinstance(data, list):
        raise ValueError("config file must contain a JSON array")

    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"config record #{index} must be a JSON object")

    return data


def build_report(configs: list[dict[str, Any]]) -> tuple[str, int, int]:
    """Build the validation report and return report text with pass/fail counts."""
    lines = [
        "Configuration Validation Report",
        "===============================",
        "",
    ]
    passed = 0
    failed = 0

    for index, config in enumerate(configs, start=1):
        raw_config_id = config.get("id")
        config_id = (
            str(raw_config_id).strip()
            if raw_config_id is not None and str(raw_config_id).strip()
            else f"record-{index}"
        )
        errors = validate_config(config)

        if errors:
            failed += 1
            lines.append(f"{config_id}: FAIL")
            for error in errors:
                lines.append(f"  - {error}")
        else:
            passed += 1
            lines.append(f"{config_id}: PASS")

        lines.append("")

    lines.append(f"Summary: {passed} passed, {failed} failed")
    return "\n".join(lines), passed, failed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate configuration records from a JSON file."
    )
    parser.add_argument(
        "config_path",
        nargs="?",
        type=Path,
        default=DEFAULT_CONFIG_PATH,
        help="Path to a JSON config file. Defaults to configs.json.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        configs = load_configs(args.config_path)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Error: {error}")
        return 2

    report, _passed, failed = build_report(configs)
    print(report)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
