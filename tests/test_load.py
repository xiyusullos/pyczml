"""Tests for CZML JSON loading / deserialization."""

import json

from pyczml.types.values import (
    Billboard,
    Boolean,
    Color,
    Double,
    Packet,
    Position,
    String,
    Uri,
)
from pyczml import CZMLDocument


# ── from_dict shorthand ────────────────────────────────

class TestFromDictShorthand:
    def test_boolean(self):
        v = Boolean.from_dict(True)
        assert v == Boolean(boolean=True)

    def test_double(self):
        v = Double.from_dict(3.14)
        assert v == Double(number=3.14)

    def test_string(self):
        v = String.from_dict("hello")
        assert v == String(string="hello")

    def test_uri(self):
        v = Uri.from_dict("https://example.com")
        assert v == Uri(uri="https://example.com")


# ── from_dict dict form ────────────────────────────────

class TestFromDictDict:
    def test_boolean_dict(self):
        v = Boolean.from_dict({"boolean": True})
        assert v == Boolean(boolean=True)

    def test_boolean_with_reference(self):
        v = Boolean.from_dict({"boolean": True, "reference": "#other.show"})
        assert v == Boolean(boolean=True, reference="#other.show")

    def test_color_rgba(self):
        v = Color.from_dict({"rgba": [255, 0, 0, 255]})
        assert v == Color(rgba=[255, 0, 0, 255])

    def test_position(self):
        v = Position.from_dict({"cartographicDegrees": [116.39, 39.91, 0.0]})
        assert v == Position(cartographicDegrees=[116.39, 39.91, 0.0])


# ── from_dict nested (graphics objects) ─────────────────

class TestFromDictNested:
    def test_billboard(self):
        v = Billboard.from_dict({
            "show": True,
            "image": "https://example.com/pin.png",
            "color": {"rgba": [255, 0, 0, 255]},
        })
        assert v.show == Boolean(boolean=True)
        assert v.image == Uri(uri="https://example.com/pin.png")
        assert v.color == Color(rgba=[255, 0, 0, 255])

    def test_billboard_scale(self):
        v = Billboard.from_dict({
            "image": "img.png",
            "scale": 1.5,
        })
        assert v.image == Uri(uri="img.png")
        assert v.scale == Double(number=1.5)

    def test_packet(self):
        v = Packet.from_dict({
            "id": "test-1",
            "billboard": {"show": True},
        })
        assert v.id == "test-1"
        assert v.billboard == Billboard(show=Boolean(boolean=True))


# ── Roundtrip ──────────────────────────────────────────

class TestRoundtrip:
    def test_simple_roundtrip(self):
        original = {
            "id": "sat-1",
            "billboard": {
                "show": True,
                "image": "https://example.com/pin.png",
                "color": {"rgba": [255, 0, 0, 255]},
            },
        }
        packet = Packet.from_dict(original)
        result = packet._to_czml()
        assert result == original

    def test_full_roundtrip(self):
        doc = CZMLDocument()
        p = doc.add_packet("test")
        p.position.cartographic_degrees = [116.39, 39.91, 0.0]
        p.billboard.image = "https://example.com/pin.png"
        p.billboard.color = [255, 0, 0, 255]
        p.billboard.scale = 1.5
        original_json = doc.to_json()

        doc2 = CZMLDocument.loads(original_json)
        re_json = doc2.to_json()

        assert json.loads(original_json) == json.loads(re_json)

    def test_multiple_packets_roundtrip(self):
        doc = CZMLDocument()
        p1 = doc.add_packet("a")
        p1.name = "Alpha"
        p2 = doc.add_packet("b")
        p2.name = "Beta"
        p2.label.text = "Beta Label"
        doc2 = CZMLDocument.loads(doc.to_json())
        assert len(doc2.packets) == 2
        assert doc2.packets[0].name == "Alpha"
        assert doc2.packets[1].name == "Beta"

    def test_packet_sub_builder_read_after_load(self):
        doc = CZMLDocument()
        p = doc.add_packet("test")
        p.billboard.color = [255, 0, 0, 255]
        j = doc.to_json()

        doc2 = CZMLDocument.loads(j)
        p2 = doc2.packets[0]
        color = p2.billboard.color
        assert isinstance(color, Color)
        assert color.rgba == [255, 0, 0, 255]

    def test_modify_after_load(self):
        doc = CZMLDocument()
        p = doc.add_packet("test")
        p.billboard.color = [255, 0, 0, 255]
        j = doc.to_json()

        doc2 = CZMLDocument.loads(j)
        p2 = doc2.packets[0]
        p2.billboard.scale = 2.0
        result = json.loads(doc2.to_json())
        assert result[0]["billboard"]["scale"] == 2.0
        assert result[0]["billboard"]["color"] == {"rgba": [255, 0, 0, 255]}

    def test_load_from_file(self, tmp_path):
        doc = CZMLDocument()
        doc.add_packet("sat-1")
        doc.add_packet("sat-2")
        json_str = doc.to_json()
        path = tmp_path / "test.czml"
        path.write_text(json_str, encoding="utf-8")

        loaded = CZMLDocument.load(str(path))
        assert len(loaded.packets) == 2
        assert loaded.packets[0].id == "sat-1"

    def test_empty_builder_after_load(self):
        """Loading a packet with no sub-objects should leave builders empty."""
        doc = CZMLDocument.loads('[{"id": "test"}]')
        p = doc.packets[0]
        assert p.id == "test"
        assert p._billboard._to_czml() is None
        assert p._point._to_czml() is None
