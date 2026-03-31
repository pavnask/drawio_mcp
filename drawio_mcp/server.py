"""Main FastMCP server implementation for Draw.io diagram operations."""

import os
import tempfile
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP, Context
from mcp.server.session import ServerSession

from drawio_mcp.diagram_processor import DrawIOProcessor
from drawio_mcp.templates import DiagramTemplates


def create_server() -> FastMCP:
    """Create and configure the Draw.io MCP server."""

    mcp = FastMCP(
        name="DrawIO Server",
        instructions="A Model Context Protocol server for reading, creating, and manipulating Draw.io diagrams. Supports diagram templates, format conversion, and image export.",
    )

    # ===== RESOURCES =====
    # Resources are read-only data endpoints for the LLM context

    @mcp.resource("drawio://templates")
    def list_diagram_templates() -> str:
        """List available diagram templates."""
        templates = DiagramTemplates.list_available_templates()
        template_list = "\n".join(
            [f"- {t['name']}: {t['description']}" for t in templates]
        )
        return f"Available diagram templates:\n{template_list}"

    @mcp.resource("drawio://info/{filepath}")
    def get_diagram_info(filepath: str) -> str:
        """Get information about a diagram file."""
        try:
            processor = DrawIOProcessor(filepath)
            load_result = processor.load()

            if "error" in load_result:
                return f"Error: {load_result['error']}"

            info = processor.get_diagram_info()
            shapes = processor.list_shapes()

            info_text = f"Diagram: {filepath}\n"
            info_text += f"Elements count: {info.get('elements_count', 'unknown')}\n"

            if shapes:
                info_text += f"\nShapes ({len(shapes)}):\n"
                for shape in shapes[:10]:  # Limit to first 10 shapes
                    info_text += f"  - ID: {shape['id']}, Type: {shape['type']}, Label: {shape['label']}\n"

                if len(shapes) > 10:
                    info_text += f"  ... and {len(shapes) - 10} more shapes\n"

            return info_text
        except Exception as e:
            return f"Error processing diagram: {str(e)}"

    @mcp.resource("drawio://content/{filepath}")
    def read_diagram_content(filepath: str) -> str:
        """Read the raw XML content of a diagram file."""
        try:
            processor = DrawIOProcessor(filepath)
            content = processor.get_content()
            if not content:
                return "File not found or empty"
            # Limit output to first 2000 chars for resource display
            return content[:2000] + ("..." if len(content) > 2000 else "")
        except Exception as e:
            return f"Error reading file: {str(e)}"

    # ===== TOOLS =====
    # Tools are actions the LLM can invoke

    @mcp.tool()
    def create_diagram_from_template(
        template_name: str, output_path: str = ""
    ) -> dict[str, str]:
        """
        Create a new diagram from a template.

        Args:
            template_name: Name of template (flowchart, wireframe, er_diagram)
            output_path: Path to save the diagram (optional, uses temp if not provided)

        Returns:
            Dictionary with creation status and path
        """
        if not output_path:
            # Create in temp directory if path not specified
            temp_dir = tempfile.gettempdir()
            output_path = os.path.join(temp_dir, f"{template_name}_diagram.xml")

        return DiagramTemplates.create_template(template_name, output_path)

    @mcp.tool()
    def read_diagram(filepath: str) -> dict[str, Any]:
        """
        Read and parse a Draw.io diagram file.

        Args:
            filepath: Path to the .xml Draw.io file

        Returns:
            Dictionary with diagram information and elements
        """
        try:
            processor = DrawIOProcessor(filepath)
            load_result = processor.load()

            if "error" in load_result:
                return load_result

            info = processor.get_diagram_info()
            shapes = processor.list_shapes()

            return {
                "status": "success",
                "filepath": filepath,
                "info": info,
                "shapes_count": len(shapes),
                "shapes": shapes,
            }
        except Exception as e:
            return {"error": f"Failed to read diagram: {str(e)}"}

    @mcp.tool()
    def add_text_element(
        filepath: str, text: str, x: int = 0, y: int = 0, width: int = 100, height: int = 30
    ) -> dict[str, str]:
        """
        Add a text element to a diagram.

        Args:
            filepath: Path to the .xml Draw.io file
            text: Text content
            x: X coordinate (default: 0)
            y: Y coordinate (default: 0)
            width: Element width (default: 100)
            height: Element height (default: 30)

        Returns:
            Status dictionary
        """
        try:
            processor = DrawIOProcessor(filepath)
            processor.load()

            success = processor.create_text_element(text, x, y, width, height)

            if success:
                processor.save()
                return {"status": "success", "message": f"Added text element: '{text}'"}
            else:
                return {"error": "Failed to add text element"}
        except Exception as e:
            return {"error": f"Failed to add element: {str(e)}"}

    @mcp.tool()
    def export_diagram(
        filepath: str, output_format: str = "svg", output_path: str = ""
    ) -> dict[str, str]:
        """
        Export a diagram to another format.

        Args:
            filepath: Path to the .xml or .drawio file
            output_format: Export format (svg, png, drawio)
            output_path: Path for output file (optional)

        Returns:
            Status dictionary with output path
        """
        try:
            if not output_path:
                # Generate output path based on format
                input_path = Path(filepath)
                output_path = str(input_path.with_suffix(f".{output_format}"))

            processor = DrawIOProcessor(filepath)
            processor.load()

            if output_format.lower() == "svg":
                return processor.export_to_svg(output_path)
            elif output_format.lower() == "drawio":
                return processor.export_to_drawio(output_path)
            elif output_format.lower() == "png":
                return processor.export_to_png(output_path)
            else:
                return {"error": f"Unsupported format: {output_format}"}

        except Exception as e:
            return {"error": f"Export failed: {str(e)}"}

    @mcp.tool()
    def get_diagram_shapes(filepath: str) -> dict[str, Any]:
        """
        Get all shapes/elements from a diagram.

        Args:
            filepath: Path to the .xml Draw.io file

        Returns:
            Dictionary with list of shapes
        """
        try:
            processor = DrawIOProcessor(filepath)
            processor.load()
            shapes = processor.list_shapes()

            return {
                "status": "success",
                "filepath": filepath,
                "total": len(shapes),
                "shapes": shapes,
            }
        except Exception as e:
            return {"error": f"Failed to get shapes: {str(e)}"}

    @mcp.tool()
    def convert_diagram_format(input_path: str, output_format: str) -> dict[str, str]:
        """
        Convert a diagram between formats.

        Args:
            input_path: Input file path
            output_format: Target format (xml, svg, png)

        Returns:
            Status with converted file path
        """
        try:
            input_file = Path(input_path)
            output_path = str(input_file.with_suffix(f".{output_format}"))

            processor = DrawIOProcessor(input_path)
            processor.load()

            if output_format.lower() == "xml":
                processor.save(output_path)
                return {"status": "success", "path": output_path}
            elif output_format.lower() == "svg":
                return processor.export_to_svg(output_path)
            elif output_format.lower() == "png":
                return processor.export_to_png(output_path)
            else:
                return {"error": f"Unsupported format: {output_format}"}

        except Exception as e:
            return {"error": f"Conversion failed: {str(e)}"}

    return mcp


if __name__ == "__main__":
    server = create_server()
    server.run(transport="stdio")
