"""Tests for diagram templates module."""

import tempfile
from pathlib import Path

import pytest

from drawio_mcp.templates import DiagramTemplates


def test_list_available_templates():
    """Test listing available templates."""
    templates = DiagramTemplates.list_available_templates()

    assert len(templates) > 0
    assert any(t["name"] == "flowchart" for t in templates)
    assert any(t["name"] == "wireframe" for t in templates)
    assert any(t["name"] == "er_diagram" for t in templates)


def test_create_flowchart_template():
    """Test creating a flowchart template."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".xml", delete=False) as f:
        output_path = f.name

    try:
        result = DiagramTemplates.create_flowchart_template(output_path)

        assert result["status"] == "success"
        assert result["template"] == "flowchart"

        # Verify file was created
        assert Path(output_path).exists()

        # Verify it contains expected elements
        with open(output_path, "r") as f:
            content = f.read()
            assert "Start" in content
            assert "Process" in content
            assert "Decision" in content

    finally:
        Path(output_path).unlink()


def test_create_wireframe_template():
    """Test creating a wireframe template."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".xml", delete=False) as f:
        output_path = f.name

    try:
        result = DiagramTemplates.create_wireframe_template(output_path)

        assert result["status"] == "success"
        assert result["template"] == "wireframe"

        # Verify file was created
        assert Path(output_path).exists()

        # Verify it contains expected elements
        with open(output_path, "r") as f:
            content = f.read()
            assert "Header" in content
            assert "Sidebar" in content
            assert "Main Content" in content

    finally:
        Path(output_path).unlink()


def test_create_template_by_name():
    """Test creating a template by name."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".xml", delete=False) as f:
        output_path = f.name

    try:
        result = DiagramTemplates.create_template("flowchart", output_path)

        assert result["status"] == "success"
        assert Path(output_path).exists()

    finally:
        Path(output_path).unlink()


def test_create_invalid_template():
    """Test creating an invalid template."""
    result = DiagramTemplates.create_template("invalid_template", "/tmp/test.xml")

    assert "error" in result
    assert "Unknown template" in result["error"]
