from validate import build_report, validate_config


def test_valid_config_passes():
    config = {
        "id": "cfg-good",
        "environment": "prod",
        "version": "1.2.0",
        "enabled": True,
        "description": "Production configuration",
    }

    assert validate_config(config) == []


def test_invalid_config_returns_expected_reasons():
    config = {
        "id": "",
        "environment": "qa",
        "version": "1.2",
        "enabled": True,
        "description": "",
    }

    errors = validate_config(config)

    assert "id must not be empty" in errors
    assert "environment must be one of: dev, staging, prod" in errors
    assert "version must use major.minor.patch format" in errors
    assert "description must not be empty when enabled is true" in errors


def test_report_includes_summary_counts():
    configs = [
        {
            "id": "cfg-pass",
            "environment": "dev",
            "version": "1.0.0",
            "enabled": False,
            "description": "",
        },
        {
            "id": "cfg-fail",
            "environment": "test",
            "version": "1.0.0",
            "enabled": False,
            "description": "",
        },
    ]

    report, passed, failed = build_report(configs)

    assert passed == 1
    assert failed == 1
    assert "Summary: 1 passed, 1 failed" in report
