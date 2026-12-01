"""Flow schema helpers that work on every supported Home Assistant version.

Home Assistant 2026.10 moved data entry flow schemas from voluptuous to
``probatio``. Home Assistant still aliases the module as ``voluptuous`` at
runtime, but the type information differs, so importing through this module
keeps both the runtime and the type checker working on older releases.
"""

from __future__ import annotations

try:  # Home Assistant 2026.10 and later
    from probatio import Required, Schema
except ImportError:  # pragma: no cover - Home Assistant 2025.11 to 2026.9
    # The two modules expose the same names with different types; mypy checks
    # both branches and only one of them is ever imported at runtime.
    from voluptuous import Required, Schema  # type: ignore[assignment]

__all__ = ["Required", "Schema"]
