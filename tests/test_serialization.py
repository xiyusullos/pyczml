"""Tests for CzmlBase serialization logic and CZML type correctness."""

from pyczml.types.base import _czml_value
from pyczml.types.enums import (
    HorizontalOrigin,
    InterpolationAlgorithm,
    LabelStyle,
)
from pyczml.types.values import (
    AlignedAxis,
    Billboard,
    Boolean,
    Color,
    Double,
    HorizontalOriginProp,
    Integer,
    Label,
    LabelStyleProp,
    Material,
    Packet,
    Point,
    Position,
    SolidColorMaterial,
    String,
    Uri,
)


# ── Shorthand serialization ────────────────────────────

def test_boolean_shorthand():
    assert Boolean(boolean=True)._to_czml() is True
    assert Boolean(boolean=False)._to_czml() is False


def test_double_shorthand():
    assert Double(number=3.14)._to_czml() == 3.14


def test_string_shorthand():
    assert String(string="hello")._to_czml() == "hello"


def test_uri_shorthand():
    assert Uri(uri="http://example.com")._to_czml() == "http://example.com"


def test_integer_shorthand():
    assert Integer(number=42)._to_czml() == 42


def test_enum_shorthand():
    val = HorizontalOriginProp(horizontalOrigin=HorizontalOrigin.CENTER)._to_czml()
    assert val == "CENTER"


# ── Dict serialization (references) ────────────────────

def test_boolean_dict_form():
    val = Boolean(boolean=True, reference="#other.show")._to_czml()
    assert val == {"boolean": True, "reference": "#other.show"}


def test_boolean_reference_only():
    val = Boolean(reference="#other.show")._to_czml()
    assert val == {"reference": "#other.show"}


def test_double_dict_form():
    val = Double(number=1.0, interpolationAlgorithm=InterpolationAlgorithm.LINEAR)._to_czml()
    assert val == {"number": 1.0, "interpolationAlgorithm": "LINEAR"}


# ── Delete ─────────────────────────────────────────────

def test_boolean_delete():
    assert Boolean(delete=True)._to_czml() == {"delete": True}


# ── Complex types (always dict) ────────────────────────

def test_color():
    val = Color(rgba=[255, 0, 0, 255])._to_czml()
    assert val == {"rgba": [255, 0, 0, 255]}


def test_position():
    val = Position(cartographicDegrees=[116.39, 39.91, 100.0])._to_czml()
    assert val == {"cartographicDegrees": [116.39, 39.91, 100.0]}


def test_aligned_axis():
    val = AlignedAxis(unitCartesian=[1.0, 0.0, 0.0])._to_czml()
    assert val == {"unitCartesian": [1.0, 0.0, 0.0]}


# ── Graphics objects ───────────────────────────────────

def test_billboard_shorthand():
    bb = Billboard(
        show=Boolean(boolean=True),
        image=Uri(uri="https://example.com/pin.png"),
        scale=Double(number=1.5),
    )
    val = bb._to_czml()
    assert val == {
        "show": True,
        "image": "https://example.com/pin.png",
        "scale": 1.5,
    }


def test_label():
    lbl = Label(
        text=String(string="Hello"),
        style=LabelStyleProp(labelStyle=LabelStyle.FILL),
        scale=Double(number=2.0),
    )
    val = lbl._to_czml()
    assert val == {
        "text": "Hello",
        "style": "FILL",
        "scale": 2.0,
    }


def test_point():
    pt = Point(
        pixelSize=Double(number=10),
        color=Color(rgba=[255, 255, 0, 255]),
    )
    val = pt._to_czml()
    assert val == {
        "pixelSize": 10,
        "color": {"rgba": [255, 255, 0, 255]},
    }


# ── Nested materials ───────────────────────────────────

def test_material_solid_color():
    mat = Material(
        solidColor=SolidColorMaterial(color=Color(rgba=[0, 255, 0, 255]))
    )
    val = mat._to_czml()
    assert val == {
        "solidColor": {"color": {"rgba": [0, 255, 0, 255]}}
    }


# ── Full packet ────────────────────────────────────────

def test_simple_packet():
    pkt = Packet(
        id="MyObject",
        name="Test Object",
        position=Position(cartographicDegrees=[116.39, 39.91, 0.0]),
        billboard=Billboard(
            show=Boolean(boolean=True),
            image=Uri(uri="https://example.com/pin.png"),
            scale=Double(number=1.5),
        ),
        point=Point(
            pixelSize=Double(number=10),
            color=Color(rgba=[255, 255, 0, 255]),
        ),
    )
    val = pkt._to_czml()
    assert val == {
        "id": "MyObject",
        "name": "Test Object",
        "position": {"cartographicDegrees": [116.39, 39.91, 0.0]},
        "billboard": {
            "show": True,
            "image": "https://example.com/pin.png",
            "scale": 1.5,
        },
        "point": {
            "pixelSize": 10,
            "color": {"rgba": [255, 255, 0, 255]},
        },
    }


def test_packet_with_reference():
    pkt = Packet(
        id="MyObject",
        billboard=Billboard(
            show=Boolean(boolean=True),
            image=Uri(reference="#OtherObject.billboard.image"),
        ),
    )
    val = pkt._to_czml()
    assert val == {
        "id": "MyObject",
        "billboard": {
            "show": True,
            "image": {"reference": "#OtherObject.billboard.image"},
        },
    }


# ── Nested CzmlBase ───────────────────────────────────

def test_recursive_serialization_depth():
    mat = Material(
        solidColor=SolidColorMaterial(
            color=Color(
                rgba=[100, 150, 200, 255],
            )
        )
    )
    val = mat._to_czml()
    assert val == {
        "solidColor": {
            "color": {"rgba": [100, 150, 200, 255]}
        }
    }


def test_czml_value_forwarding():
    assert _czml_value(None) is None
    assert _czml_value(True) is True
    assert _czml_value(42) == 42
    assert _czml_value("text") == "text"
    assert _czml_value([1, 2, 3]) == [1, 2, 3]
    assert _czml_value({"key": "val"}) == {"key": "val"}
