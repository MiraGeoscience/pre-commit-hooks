# '''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
#  Copyright (c) 2024-2026 Mira Geoscience Ltd.                                      '
#                                                                                   '
#  This file is part of mirageoscience.pre-commit-hooks package.                    '
#                                                                                   '
#  mirageoscience.pre-commit-hooks is distributed under the terms and conditions    '
#  of the MIT License (see LICENSE file at the root of this source code package).   '
# '''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

from __future__ import annotations

import sys
from collections.abc import Iterator
from contextlib import contextmanager

import tomlkit
import yaml


def print_invalid_configuration(kind: str, error: Exception) -> None:
    """Print a consistent CLI error for invalid hook configuration."""
    print(f"Invalid {kind} configuration: {error}", file=sys.stderr)


def report_validation_result(errors: list[str] | None, success_message: str) -> int:
    """Report manifest validation results and return the CLI status."""
    if errors is None:
        # Manifest parsing/validation raised an expected error inside manifest_error.
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(success_message)
    return 0


@contextmanager
def manifest_error(kind: str) -> Iterator[list[Exception]]:
    """Report expected errors while parsing or validating a manifest."""
    errors: list[Exception] = []
    try:
        yield errors
    except (
        ValueError,
        KeyError,
        TypeError,
        tomlkit.exceptions.ParseError,
        yaml.YAMLError,
    ) as error:
        errors.append(error)
        print_invalid_configuration(kind, error)
