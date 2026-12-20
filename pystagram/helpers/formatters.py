from collections.abc import Sequence
from enum import Enum


def format_fields(fields: Sequence[str | Enum] | None) -> str | None:
    """Format field names or enums as a comma-separated query parameter."""
    if fields is None:
        return None
    if isinstance(fields, str):
        return fields
    return ",".join(
        str(field.value) if isinstance(field, Enum) else field for field in fields
    )


def format_values(values: Sequence[Enum | str]) -> str:
    """Format enum or string values as a comma-separated query parameter."""
    return ",".join(
        str(value.value) if isinstance(value, Enum) else value for value in values
    )


def enum_value(value: Enum | str | None) -> str | None:
    """Return the raw value of an enum, leaving strings and None unchanged."""
    if value is None:
        return None
    return str(value.value) if isinstance(value, Enum) else value
