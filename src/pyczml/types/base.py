"""CzmlBase: universal serialization engine for all CZML dataclasses."""

from __future__ import annotations

import dataclasses
from enum import Enum
from typing import Any, cast


# Fields that are serialization metadata, never shorthand payload
_META_FIELDS = frozenset({
    'delete',
    'reference',
    'referenceFrame',
    'epoch',
    'interpolationAlgorithm',
    'interpolationDegree',
    'forwardExtrapolationType',
    'forwardExtrapolationDuration',
    'backwardExtrapolationType',
    'backwardExtrapolationDuration',
})


class CzmlBase:
    """
    Mixin for CZML dataclasses.

    Provides automatic ``_to_czml()`` that follows CZML serialization rules:

    * **Shorthand** — If only one payload field is set (a bool, int, float,
      str, or Enum) and no metadata fields, returns the raw value directly.
    * **Dict** — Otherwise returns ``{field: value, ...}`` with all
      non-|None| fields recursively serialized.
    * **Delete** — ``{'delete': True}`` when delete is the only field.

    Subclasses may set ``_allow_shorthand = False`` to disable the shorthand
    rule (used for graphics objects and composite types).
    """

    _allow_shorthand: bool = True

    def _to_czml(self) -> Any:
        dc = cast(type, self)  # runtime: decorated with @dataclass
        fields = {
            f.name: getattr(self, f.name)
            for f in dataclasses.fields(dc)
        }
        non_null = {k: v for k, v in fields.items() if v is not None}

        if not non_null:
            return None
        if non_null == {'delete': True}:
            return {'delete': True}

        payload = {k: v for k, v in non_null.items() if k not in _META_FIELDS}
        has_meta = bool(non_null.keys() - payload.keys())

        # Shorthand: single payload field, no metadata
        if self._allow_shorthand and len(payload) == 1 and not has_meta:
            k, v = next(iter(payload.items()))
            if isinstance(v, (bool, int, float, str, Enum)):
                return v.value if isinstance(v, Enum) else v

        # Dict form: serialize all fields recursively
        return {k: _czml_value(v) for k, v in non_null.items()}

    @classmethod
    def from_dict(cls, data: Any) -> Any:
        """Deserialize a CZML JSON value into this dataclass type.

        Handles both shorthand (bare value) and dict forms.
        """
        if not isinstance(data, dict):
            return cls._from_shorthand(data)
        hints = typing.get_type_hints(cls)
        kwargs: dict[str, Any] = {}
        for f in dataclasses.fields(cls):
            if f.name not in data:
                continue
            raw = data[f.name]
            if raw is None:
                continue
            kwargs[f.name] = _deserialize(raw, hints.get(f.name, Any))
        return cls(**kwargs)

    @classmethod
    def _from_shorthand(cls, value: Any) -> Any:
        """Create instance from a bare shorthand value."""
        hints = typing.get_type_hints(cls)
        for f in dataclasses.fields(cls):
            if f.name in _META_FIELDS or f.name.startswith('_'):
                continue
            ftype = hints.get(f.name, Any)
            if _type_matches(ftype, value):
                return cls(**{f.name: value})
        # Fallback: first non-meta field
        for f in _payload_fields(cls):
            return cls(**{f.name: value})
        return cls()


def _czml_value(obj: Any) -> Any:
    """Recursively convert a Python value to JSON-compatible CZML."""
    if obj is None:
        return None
    if isinstance(obj, CzmlBase):
        return obj._to_czml()
    if isinstance(obj, Enum):
        return obj.value
    if isinstance(obj, list):
        return [_czml_value(item) for item in obj]
    if isinstance(obj, dict):
        return {k: _czml_value(v) for k, v in obj.items()}
    return obj


# ── Deserialization ────────────────────────────────────

import typing, types as _types  # noqa: E402


def _deserialize(value: Any, target: Any) -> Any:
    """Recursively convert a CZML JSON value into a Python object of *target* type."""
    if value is None:
        return None
    if target is Any or target is None:
        return value

    # types.UnionType (Python 3.10+: int | str)
    if isinstance(target, _types.UnionType):
        for arg in getattr(target, '__args__', ()):
            if isinstance(arg, type) and issubclass(arg, CzmlBase):
                return arg.from_dict(value)
        return value

    # typing.Union (older style)
    origin = getattr(target, '__origin__', None)
    if origin is typing.Union:
        for arg in getattr(target, '__args__', ()):
            if isinstance(arg, type) and issubclass(arg, CzmlBase):
                return arg.from_dict(value)
        return value

    # CzmlBase subclass
    if isinstance(target, type) and issubclass(target, CzmlBase):
        return target.from_dict(value)

    # Enum
    if isinstance(target, type) and issubclass(target, Enum):
        return target(value)

    # list[T]
    if origin is list:
        item_type = Any
        args = getattr(target, '__args__', ())
        if args:
            item_type = args[0]
        return [_deserialize(v, item_type) for v in value]

    return value


def _payload_fields(cls: type) -> list[Any]:
    """Return non-meta, non-underscore field names for *cls*."""
    return [
        f for f in dataclasses.fields(cls)
        if f.name not in _META_FIELDS and not f.name.startswith('_')
    ]


def _type_matches(ftype: Any, value: Any) -> bool:
    """Check whether *value* could be assigned to a field of type *ftype*."""
    if isinstance(value, bool):
        return ftype is bool or _type_is(ftype, bool)
    if isinstance(value, int):
        return ftype is int or _type_is(ftype, int) or _type_is(ftype, float)
    if isinstance(value, float):
        return ftype is float or _type_is(ftype, int) or _type_is(ftype, float)
    if isinstance(value, str):
        return ftype is str
    if isinstance(value, list):
        origin = getattr(ftype, '__origin__', None)
        return origin is list
    return False


def _type_is(ftype: Any, t: type) -> bool:
    """Check whether *t* appears in *ftype* (including inside Union)."""
    if ftype is t:
        return True
    if isinstance(ftype, _types.UnionType):
        return any(_type_is(a, t) for a in getattr(ftype, '__args__', ()))
    origin = getattr(ftype, '__origin__', None)
    if origin is typing.Union:
        return any(_type_is(a, t) for a in getattr(ftype, '__args__', ()))
    return False
