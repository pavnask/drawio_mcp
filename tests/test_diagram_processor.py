"""Tests for diagram processor module."""

import tempfile
from pathlib import Path

import pytest

from drawio_mcp.diagram_processor import DrawIOProcessor


@pytest.fixture
def temp_diagram_file():
    """Create a temporary diagram file for testing."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".xml", delete=False) as f:
        f.write(
            """<?xml version="1.0" encoding="UTF-8"?>
<mxGraphModel dx="0" dy="0" grid="1" gridSize="10">
  <root>
    <mxCell id="0"/>
    <mxCell id="1" parent="0"/>
    <mxCell id="2" value="Test" style="text;" vertex="1" parent="1">
      <mxGeometry x="0" y="0" width="100" height="50" as="geometry"/>
    </mxCell>
  </root>
</mxGraphModel>"""
        )
        yield f.name

    # Cleanup
    Path(f.name).unlink()


def test_load_diagram(temp_diagram_file):
    """Test loading a diagram file."""
    processor = DrawIOProcessor(temp_diagram_file)
    result = processor.load()

    assert result["status"] == "success"
    assert processor.root is not None


def test_list_shapes(temp_diagram_file):
    """Test listing shapes in a diagram."""
    processor = DrawIOProcessor(temp_diagram_file)
    processor.load()
    shapes = processor.list_shapes()

    assert len(shapes) > 0
    assert any(shape["label"] == "Test" for shape in shapes)


def test_add_text_element(temp_diagram_file):
    """Test adding a text element to a diagram."""
    processor = DrawIOProcessor(temp_diagram_file)
    processor.load()

    success = processor.create_text_element("New Element", x=50, y=100)
    assert success is True

    shapes = processor.list_shapes()
    assert any(shape["label"] == "New Element" for shape in shapes)
