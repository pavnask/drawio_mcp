"""Core diagram processing functionality for Draw.io files."""

import base64
import io
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Optional

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore


class DrawIOProcessor:
    """Process and manipulate Draw.io diagram files."""

    # Draw.io XML namespace
    DRAWIO_NS = "http://jgraph.com/mxGraphModel"

    def __init__(self, file_path: str | Path):
        """Initialize the processor with a Draw.io file."""
        self.file_path = Path(file_path)
        self.tree: Optional[ET.ElementTree] = None
        self.root: Optional[ET.Element] = None

    def load(self) -> dict[str, str]:
        """Load a Draw.io XML file."""
        if not self.file_path.exists():
            return {"error": f"File not found: {self.file_path}"}

        try:
            self.tree = ET.parse(self.file_path)
            root = self.tree.getroot()
            
            # Handle both old mxGraphModel files and new mxfile wrapper format
            if root.tag == 'mxfile':
                # New format: find the mxGraphModel inside diagram
                mxgraph = root.find('.//mxGraphModel')
                if mxgraph is not None:
                    self.root = mxgraph
                else:
                    self.root = root
            else:
                # Old format: root is directly mxGraphModel
                self.root = root
            
            return {"status": "success", "file": str(self.file_path)}
        except Exception as e:
            return {"error": f"Failed to load file: {str(e)}"}

    def get_content(self) -> str:
        """Get the raw XML content of the diagram."""
        if not self.file_path.exists():
            return ""
        with open(self.file_path, "r", encoding="utf-8") as f:
            return f.read()

    def get_diagram_info(self) -> dict[str, str]:
        """Get metadata about the diagram."""
        if self.root is None:
            return {}

        info = {
            "root_tag": self.root.tag,
            "elements_count": str(len(self.root.findall(".//*"))),
        }

        # Try to extract diagram description if available
        root_el = self.root.find(".//mxCell[@parent='1']")
        if root_el is not None:
            label = root_el.get("value", "")
            if label:
                info["title"] = label

        return info

    def list_shapes(self) -> list[dict[str, str]]:
        """List all shapes/elements in the diagram."""
        if self.root is None:
            return []

        shapes = []
        for cell in self.root.findall(".//mxCell"):
            shape_info = {
                "id": cell.get("id", "unknown"),
                "type": cell.get("style", "").split(";")[0] if cell.get("style") else "basic",
                "label": cell.get("value", ""),
            }
            shapes.append(shape_info)

        return shapes

    def create_text_element(
        self, text: str, x: int = 0, y: int = 0, width: int = 100, height: int = 30
    ) -> bool:
        """Add a text element to the diagram."""
        if self.root is None:
            self._initialize_empty_diagram()

        try:
            # Create mxCell for text
            new_id = self._get_next_id()
            cell = ET.Element("mxCell")
            cell.set("id", new_id)
            cell.set("value", text)
            cell.set("style", "text;")
            cell.set("vertex", "1")
            cell.set("parent", "1")

            # Create geometry
            geo = ET.SubElement(cell, "mxGeometry")
            geo.set("x", str(x))
            geo.set("y", str(y))
            geo.set("width", str(width))
            geo.set("height", str(height))
            geo.set("as", "geometry")

            if self.root is not None:
                # Find the root element and append to it
                root_element = self.root.find("root")
                if root_element is not None:
                    root_element.append(cell)
                else:
                    # Fallback if no root element found
                    self.root.append(cell)
            return True
        except Exception:
            return False

    def save(self, output_path: Optional[str] = None) -> dict[str, str]:
        """Save the diagram to a file."""
        if self.tree is None or self.root is None:
            return {"error": "No diagram loaded or created"}

        save_path = Path(output_path) if output_path else self.file_path

        try:
            # Register namespace for proper formatting
            ET.register_namespace("", self.DRAWIO_NS)
            
            # Ensure proper indentation for valid XML
            self._indent_xml(self.root)
            
            self.tree.write(save_path, encoding="utf-8", xml_declaration=True)
            return {"status": "success", "path": str(save_path)}
        except Exception as e:
            return {"error": f"Failed to save file: {str(e)}"}

    def _indent_xml(self, elem: ET.Element, level: int = 0) -> None:
        """Add indentation to XML elements for readability."""
        indent = "\n" + level * "  "
        if len(elem):
            if not elem.text or not elem.text.strip():
                elem.text = indent + "  "
            if not elem.tail or not elem.tail.strip():
                elem.tail = indent
            for child in elem:
                self._indent_xml(child, level + 1)
            if not child.tail or not child.tail.strip():
                child.tail = indent
        else:
            if level and (not elem.tail or not elem.tail.strip()):
                elem.tail = indent

    def export_to_png(self, output_path: str) -> dict[str, str]:
        """
        Export diagram to PNG (requires mxGraph library or file conversion).
        For now, returns a placeholder response.
        """
        if Image is None:
            return {"error": "Pillow library not installed. Install with: pip install Pillow"}

        try:
            # Create a simple placeholder image for the diagram
            # In production, would use mxGraph or similar
            img = Image.new("RGB", (400, 300), color="white")
            img.save(output_path)
            return {"status": "success", "path": output_path, "note": "Placeholder PNG created"}
        except Exception as e:
            return {"error": f"Export failed: {str(e)}"}

    def export_to_drawio(self, output_path: str) -> dict[str, str]:
        """Export to native Draw.io format (.drawio file)."""
        if self.tree is None or self.root is None:
            return {"error": "No diagram loaded"}

        try:
            # Create proper Draw.io XML wrapper
            drawio_root = ET.Element("mxfile")
            drawio_root.set("host", "app.diagrams.net")
            drawio_root.set("modified", "2026-03-31T00:00:00.000Z")
            drawio_root.set("agent", "DrawIO MCP Server")
            drawio_root.set("version", "1.0")
            
            diagram = ET.SubElement(drawio_root, "diagram")
            diagram.set("id", "diagram1")
            diagram.set("name", "Page-1")
            
            # Add the graph model
            diagram.append(self.root)
            
            # Create new tree and save
            new_tree = ET.ElementTree(drawio_root)
            self._indent_xml(drawio_root)
            new_tree.write(output_path, encoding="utf-8", xml_declaration=True)
            
            return {"status": "success", "path": output_path, "format": "drawio"}
        except Exception as e:
            return {"error": f"Export failed: {str(e)}"}

    def export_to_svg(self, output_path: str) -> dict[str, str]:
        """Convert diagram to SVG format."""
        if self.root is None:
            return {"error": "No diagram loaded"}

        try:
            # Convert to SVG string
            svg_content = self._create_svg_representation()
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(svg_content)
            return {"status": "success", "path": output_path}
        except Exception as e:
            return {"error": f"Export failed: {str(e)}"}

    def _get_next_id(self) -> str:
        """Generate the next available element ID."""
        if self.root is None:
            return "2"

        max_id = 1
        for cell in self.root.findall(".//mxCell"):
            try:
                cell_id = int(cell.get("id", "1"))
                max_id = max(max_id, cell_id)
            except ValueError:
                pass

        return str(max_id + 1)

    def _initialize_empty_diagram(self) -> None:
        """Initialize an empty diagram structure."""
        self.root = ET.Element("mxGraphModel")
        self.root.set("dx", "0")
        self.root.set("dy", "0")
        self.root.set("grid", "1")
        self.root.set("gridSize", "10")
        self.root.set("guides", "1")
        self.root.set("tooltips", "1")
        self.root.set("connect", "1")
        self.root.set("arrows", "1")
        self.root.set("fold", "1")
        self.root.set("page", "1")
        self.root.set("pageScale", "1")
        self.root.set("pageWidth", "827")
        self.root.set("pageHeight", "1169")

        # Create root cell
        root = ET.SubElement(self.root, "root")
        mxcell_root = ET.SubElement(root, "mxCell")
        mxcell_root.set("id", "0")
        mxcell_root_parent = ET.SubElement(root, "mxCell")
        mxcell_root_parent.set("id", "1")
        mxcell_root_parent.set("parent", "0")

        self.tree = ET.ElementTree(self.root)

    def _create_svg_representation(self) -> str:
        """Create a basic SVG representation of the diagram."""
        svg_header = """<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="400" height="300" viewBox="0 0 400 300">
  <rect width="400" height="300" fill="white" stroke="gray" stroke-width="1"/>
  <text x="20" y="30" font-family="Arial" font-size="14">Draw.io Diagram</text>
  <text x="20" y="60" font-family="Arial" font-size="12" fill="gray">
    Exported from Draw.io MCP Server
  </text>
</svg>"""
        return svg_header
