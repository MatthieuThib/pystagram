import json
from collections.abc import Mapping, Sequence
from enum import Enum
from typing import Any


def format_fields(fields: Sequence[str | Enum] | None) -> str | None:
    """Format field names or enums as a comma-separated query parameter."""
    if fields is None:
        return None
    if isinstance(fields, str):
        return fields
    return ",".join(
        str(field.value) if isinstance(field, Enum) else field for field in fields
    )


def format_values(values: Sequence[Enum | str] | Enum) -> str:
    """Format enum or string values as a comma-separated query parameter."""
    if isinstance(values, Enum):
        return str(values.value)
    if isinstance(values, str):
        return values
    return ",".join(
        str(value.value) if isinstance(value, Enum) else value for value in values
    )


def enum_value(value: Enum | str | None) -> str | None:
    """Return the raw value of an enum, leaving strings and None unchanged."""
    if value is None:
        return None
    return str(value.value) if isinstance(value, Enum) else value


def encode_value(value: Any) -> Any:
    """Encode a parameter the way the Graph API expects it.

    Booleans are lowercased, lists and dictionaries are sent as JSON.
    """
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (list, tuple, Mapping)):
        return json.dumps(value, separators=(",", ":"), ensure_ascii=False)
    return value


def encode_params(params: Mapping[str, Any]) -> dict[str, Any]:
    """Encode every parameter, leaving out those set to None."""
    return {key: encode_value(value) for key, value in params.items() if value is not None}
