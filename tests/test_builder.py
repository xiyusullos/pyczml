"""Tests for the builder layer (CZMLPacket + CZMLDocument)."""

import json

from pyczml.builder.packet import CZMLDocument, CZMLPacket


def test_packet_id():
    p = CZMLPacket("test-id")
    assert p.id == "test-id"
    assert p._to_czml()["id"] == "test-id"


def test_packet_simple_properties():
    p = CZMLPacket("obj-1")
    p.name = "My Object"
    p.parent = "parent-1"
    p.version = "1.0"

    val = p._to_czml()
    assert val["name"] == "My Object"
    assert val["parent"] == "parent-1"
    assert val["version"] == "1.0"


def test_position_cartographic_degrees():
    p = CZMLPacket("pos-test")
    p.position.cartographic_degrees = [116.39, 39.91, 100.0]

    val = p._to_czml()
    assert val["position"] == {
        "cartographicDegrees": [116.39, 39.91, 100.0]
    }


def test_billboard_simple():
    p = CZMLPacket("bb-test")
    p.billboard.image = "https://example.com/pin.png"
    p.billboard.scale = 1.5
    p.billboard.color = [255, 0, 0, 255]

    val = p._to_czml()
    assert val["billboard"] == {
        "image": "https://example.com/pin.png",
        "scale": 1.5,
        "color": {"rgba": [255, 0, 0, 255]},
    }


def test_billboard_show():
    p = CZMLPacket("bb-show")
    p.billboard.show = True

    val = p._to_czml()
    assert val["billboard"] == {"show": True}


def test_label_text():
    p = CZMLPacket("lbl-test")
    p.label.text = "Hello World"
    p.label.scale = 2.0

    val = p._to_czml()
    assert val["label"] == {"text": "Hello World", "scale": 2.0}


def test_point():
    p = CZMLPacket("pt-test")
    p.point.pixel_size = 10
    p.point.color = [255, 255, 0, 255]

    val = p._to_czml()
    assert val["point"] == {
        "pixelSize": 10,
        "color": {"rgba": [255, 255, 0, 255]},
    }


def test_packet_delete():
    p = CZMLPacket("delete-me")
    p.delete = True

    val = p._to_czml()
    assert val == {"id": "delete-me", "delete": True}


# ── Document tests ────────────────────────────────────

def test_empty_document():
    doc = CZMLDocument()
    assert doc.to_json() == "[]"


def test_document_one_packet():
    doc = CZMLDocument()
    p = doc.add_packet("sat-1")
    p.position.cartographic_degrees = [0.0, 0.0, 0.0]

    raw = json.loads(doc.to_json())
    assert len(raw) == 1
    assert raw[0]["id"] == "sat-1"
    assert raw[0]["position"] == {"cartographicDegrees": [0.0, 0.0, 0.0]}


def test_document_multiple_packets():
    doc = CZMLDocument()
    p1 = doc.add_packet("a")
    p1.billboard.image = "a.png"
    p2 = doc.add_packet("b")
    p2.billboard.image = "b.png"

    doc_json = doc.to_json()
    assert doc_json.count('"id"') == 2

    raw = json.loads(doc_json)
    assert len(raw) == 2
    assert raw[0]["id"] == "a"
    assert raw[1]["id"] == "b"


def test_document_indent():
    doc = CZMLDocument()
    doc.add_packet("x")
    formatted = doc.to_json(indent=2)
    assert "\n" in formatted


# ── Complex scenario ──────────────────────────────────

def test_complex_scenario():
    doc = CZMLDocument()
    doc_p = doc.add_packet("document")
    doc_p.version = "1.0"

    sat = doc.add_packet("satellite-1")
    sat.name = "Test Satellite"
    sat.position.cartographic_degrees = [116.39, 39.91, 500000.0]
    sat.billboard.image = "https://example.com/satellite.png"
    sat.billboard.scale = 0.5
    sat.label.text = "SAT-1"
    sat.label.font = "12px sans-serif"
    sat.point.pixel_size = 8
    sat.point.color = [0, 255, 255, 255]

    raw = json.loads(doc.to_json())
    assert len(raw) == 2

    doc_pkt = raw[0]
    assert doc_pkt["id"] == "document"
    assert doc_pkt["version"] == "1.0"

    sat_pkt = raw[1]
    assert sat_pkt["id"] == "satellite-1"
    assert sat_pkt["name"] == "Test Satellite"
    assert "position" in sat_pkt
    assert "billboard" in sat_pkt
    assert "label" in sat_pkt
    assert "point" in sat_pkt
