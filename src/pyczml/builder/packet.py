"""Builder layer: snake_case property API over CZML dataclasses."""

from __future__ import annotations

import dataclasses
import json
from typing import Any

from ..types import values as v


# ── Naming helpers ────────────────────────────────────

def _to_camel(snake: str) -> str:
    """snake_case → camelCase (preserving agi_ prefix)."""
    if snake.startswith('agi_'):
        return 'agi_' + _to_camel(snake[4:])
    parts = snake.split('_')
    return parts[0] + ''.join(p.capitalize() for p in parts[1:])


# ── Generic builder base ──────────────────────────────

_RAW_TYPES = {bool, int, float, str}


class _Builder:
    """Wraps a CZML dataclass, converting snake_case attrs to camelCase fields.

    Setting ``builder.foo_bar = val`` translates to ``data.fooBar = val``.
    When *val* is a raw Python type (bool, int, float, str), it is
    automatically wrapped in the corresponding single-field dataclass.
    """

    def __init__(self, data_cls: type, data: Any = None):
        self._data_cls = data_cls
        self._data = data if data is not None else data_cls()

    def __getattr__(self, name: str) -> Any:
        if name.startswith('_'):
            raise AttributeError(name)
        camel = _to_camel(name)
        if not hasattr(self._data, camel):
            raise AttributeError(f"{type(self._data).__name__} has no field '{camel}'")
        return getattr(self._data, camel)

    def __setattr__(self, name: str, value: Any) -> None:
        if name.startswith('_'):
            super().__setattr__(name, value)
            return
        camel = _to_camel(name)
        if not hasattr(self._data, camel):
            raise AttributeError(f"{type(self._data).__name__} has no field '{camel}'")
        value = self._wrap_value(camel, value)
        setattr(self._data, camel, value)

    def _wrap_value(self, field: str, value: Any) -> Any:
        """Auto-wrap a raw Python value into its CZML wrapper type."""
        import typing, types
        if type(value) in _RAW_TYPES:
            wrapper = self._infer_wrapper(field)
            if wrapper is not None:
                return wrapper(value)
        if isinstance(value, list):
            wrapper = self._infer_wrapper(field)
            if wrapper is not None:
                hints = typing.get_type_hints(wrapper)
                for fname, ftype in hints.items():
                    if fname == '_allow_shorthand':
                        continue
                    # Unwrap UnionType to check if any member is a list
                    candidates = [ftype]
                    if isinstance(ftype, types.UnionType):
                        candidates = list(getattr(ftype, '__args__', []))
                    for t in candidates:
                        origin = getattr(t, '__origin__', None)
                        if origin is list:
                            return wrapper(**{fname: value})
        return value

    def _infer_wrapper(self, field: str) -> Any:
        """Guess the wrapper type for a raw value."""
        import typing, types
        hints = typing.get_type_hints(self._data_cls)
        ft = hints.get(field)
        if ft is None:
            return None
        # Python 3.10+: int | str creates types.UnionType (no __origin__)
        if isinstance(ft, types.UnionType):
            for arg in getattr(ft, '__args__', ()):
                if isinstance(arg, type) and issubclass(arg, v.CzmlBase):
                    return arg
        origin = getattr(ft, '__origin__', None)
        if origin is typing.Union:
            for arg in getattr(ft, '__args__', ()):
                if isinstance(arg, type) and issubclass(arg, v.CzmlBase):
                    return arg
        if isinstance(ft, type) and issubclass(ft, v.CzmlBase):
            return ft
        return None

    def _to_czml(self) -> Any:
        return self._data._to_czml()


def _payload_field(cls: type) -> dataclasses.Field | None:
    """Return the first non-meta field of a dataclass."""
    try:
        for f in dataclasses.fields(cls):
            if f.name not in ('reference', 'delete', 'epoch',
                              'interpolationAlgorithm', 'interpolationDegree',
                              'forwardExtrapolationType', 'forwardExtrapolationDuration',
                              'backwardExtrapolationType', 'backwardExtrapolationDuration',
                              'referenceFrame', 'velocityReference'):
                return f
    except TypeError:
        pass
    return None


# Build wrapper map from value types
_WRAPPER_MAP: dict[str, type] = {}
for _name in dir(v):
    _obj = getattr(v, _name)
    if isinstance(_obj, type) and issubclass(_obj, (v.CzmlBase,)) and _obj is not v.CzmlBase:
        _WRAPPER_MAP[_name] = _obj


# ── Convenience wrappers ──────────────────────────────

class _PositionBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Position)

    @property
    def cartographic_degrees(self) -> list[float] | None:
        return self._data.cartographicDegrees

    @cartographic_degrees.setter
    def cartographic_degrees(self, val: list[float]):
        self._data.cartographicDegrees = val


class _BillboardBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Billboard)


class _LabelBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Label)


class _PointBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Point)


class _ModelBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Model)


class _PathBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Path)


class _PolygonBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Polygon)


class _PolylineBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Polyline)


class _BoxBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Box)


class _EllipseBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Ellipse)


class _EllipsoidBuilder(_Builder):
    def __init__(self):
        super().__init__(v.Ellipsoid)


# ── Packet builder ────────────────────────────────────

class CZMLPacket:
    """User-facing builder for a single CZML ``Packet``.

    Examples
    --------
    >>> p = CZMLPacket("sat-1")
    >>> p.position.cartographic_degrees = [116.39, 39.91, 0.0]
    >>> p.billboard.image = "https://example.com/pin.png"
    >>> p.billboard.scale = 1.5
    """

    def __init__(self, id: str | None = None):
        self._packet = v.Packet()
        self._position = _PositionBuilder()
        self._billboard = _BillboardBuilder()
        self._label = _LabelBuilder()
        self._point = _PointBuilder()
        self._model = _ModelBuilder()
        self._path = _PathBuilder()
        self._polygon = _PolygonBuilder()
        self._polyline = _PolylineBuilder()
        self._box = _BoxBuilder()
        self._ellipse = _EllipseBuilder()
        self._ellipsoid = _EllipsoidBuilder()
        if id is not None:
            self._packet.id = id

    # ── Simple properties ─────────────────────────────
    @property
    def id(self) -> str | None:
        return self._packet.id

    @id.setter
    def id(self, val: str):
        self._packet.id = val

    @property
    def delete(self) -> bool | None:
        return self._packet.delete

    @delete.setter
    def delete(self, val: bool):
        self._packet.delete = val

    @property
    def name(self) -> str | None:
        return self._packet.name

    @name.setter
    def name(self, val: str):
        self._packet.name = val

    @property
    def parent(self) -> str | None:
        return self._packet.parent

    @parent.setter
    def parent(self, val: str):
        self._packet.parent = val

    @property
    def version(self) -> str | None:
        return self._packet.version

    @version.setter
    def version(self, val: str):
        self._packet.version = val

    @property
    def availability(self) -> str | list[str] | None:
        return self._packet.availability

    @availability.setter
    def availability(self, val: str | list[str]):
        self._packet.availability = val

    # ── Create from parsed Packet ──────────────────────
    @classmethod
    def _from_packet(cls, packet: v.Packet) -> CZMLPacket:
        """Create a CZMLPacket wrapping an already-parsed Packet dataclass."""
        self = cls.__new__(cls)
        CZMLPacket.__init__(self)
        self._packet = packet
        for sub_name in ('position', 'billboard', 'label', 'point', 'model',
                         'path', 'polygon', 'polyline', 'box', 'ellipse', 'ellipsoid'):
            parsed = getattr(packet, sub_name, None)
            if parsed is not None:
                getattr(self, f'_{sub_name}')._data = parsed
        return self

    # ── Sub-object accessors ─────────────────────────
    @property
    def position(self) -> _PositionBuilder:
        return self._position

    @position.setter
    def position(self, val: v.Position):
        self._packet.position = val

    @property
    def billboard(self) -> _BillboardBuilder:
        return self._billboard

    @property
    def label(self) -> _LabelBuilder:
        return self._label

    @property
    def point(self) -> _PointBuilder:
        return self._point

    @property
    def model(self) -> _ModelBuilder:
        return self._model

    @property
    def path(self) -> _PathBuilder:
        return self._path

    @property
    def polygon(self) -> _PolygonBuilder:
        return self._polygon

    @property
    def polyline(self) -> _PolylineBuilder:
        return self._polyline

    @property
    def box(self) -> _BoxBuilder:
        return self._box

    @property
    def ellipse(self) -> _EllipseBuilder:
        return self._ellipse

    @property
    def ellipsoid(self) -> _EllipsoidBuilder:
        return self._ellipsoid

    # ── Serialization ─────────────────────────────────
    def _to_czml(self) -> dict:
        self._sync()
        return self._packet._to_czml()

    def _sync(self):
        """Copy builder data back into the underlying Packet dataclass."""
        for attr, builder in (
            ('position', self._position),
            ('billboard', self._billboard),
            ('label', self._label),
            ('point', self._point),
            ('model', self._model),
            ('path', self._path),
            ('polygon', self._polygon),
            ('polyline', self._polyline),
            ('box', self._box),
            ('ellipse', self._ellipse),
            ('ellipsoid', self._ellipsoid),
        ):
            val = getattr(self, f'_{attr}')
            if val._to_czml() is not None:
                setattr(self._packet, attr, val._data)


# ── Document builder ──────────────────────────────────

class CZMLDocument:
    """A CZML document: a list of packets.

    Examples
    --------
    >>> doc = CZMLDocument()
    >>> p = doc.add_packet("sat-1")
    >>> p.position.cartographic_degrees = [116.39, 39.91, 0.0]
    >>> print(doc.to_json(indent=2))
    """

    def __init__(self, packets: list[CZMLPacket] | None = None):
        self._packets: list[CZMLPacket] = packets or []

    @property
    def packets(self) -> list[CZMLPacket]:
        return self._packets

    def add_packet(self, id: str | None = None) -> CZMLPacket:
        p = CZMLPacket(id)
        self._packets.append(p)
        return p

    # ── Loading ────────────────────────────────────────
    @classmethod
    def loads(cls, json_str: str) -> CZMLDocument:
        """Deserialize a CZML JSON string into a ``CZMLDocument``."""
        data = json.loads(json_str)
        packets = []
        for item in data:
            packet_obj = v.Packet.from_dict(item)
            packets.append(CZMLPacket._from_packet(packet_obj))
        return cls(packets)

    @classmethod
    def load(cls, path: str) -> CZMLDocument:
        """Deserialize a CZML JSON file into a ``CZMLDocument``."""
        import pathlib
        text = pathlib.Path(path).read_text(encoding='utf-8')
        return cls.loads(text)

    def to_json(self, indent: int | None = None, **kwds: Any) -> str:
        data = [p._to_czml() for p in self._packets]
        data = [d for d in data if d is not None]
        return json.dumps(data, indent=indent, ensure_ascii=False, **kwds)
