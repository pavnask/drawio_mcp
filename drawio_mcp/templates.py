"""Built-in diagram templates for Draw.io."""

import tempfile
from pathlib import Path


class DiagramTemplates:
    """Provides ready-to-use diagram templates."""

    @staticmethod
    def create_flowchart_template(output_path: str) -> dict[str, str]:
        """Create a basic flowchart template."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net" modified="2026-03-31T00:00:00.000Z" agent="DrawIO MCP" version="1.0">
  <diagram id="diagram1" name="Page-1">
    <mxGraphModel dx="0" dy="0" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="2" value="Start" style="ellipse;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="150" y="50" width="100" height="50" as="geometry"/>
        </mxCell>
        <mxCell id="3" value="Process" style="rectangle;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="150" y="150" width="100" height="50" as="geometry"/>
        </mxCell>
        <mxCell id="4" value="Decision" style="rhombus;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="150" y="270" width="100" height="80" as="geometry"/>
        </mxCell>
        <mxCell id="5" value="End" style="ellipse;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="150" y="410" width="100" height="50" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

        try:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(xml_content)
            return {"status": "success", "template": "flowchart", "path": output_path}
        except Exception as e:
            return {"error": f"Failed to create template: {str(e)}"}

    @staticmethod
    def create_wireframe_template(output_path: str) -> dict[str, str]:
        """Create a basic UI wireframe template."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net" modified="2026-03-31T00:00:00.000Z" agent="DrawIO MCP" version="1.0">
  <diagram id="diagram1" name="Page-1">
    <mxGraphModel dx="0" dy="0" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="2" value="Header" style="rectangle;fillColor=#cccccc;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="50" y="20" width="700" height="60" as="geometry"/>
        </mxCell>
        <mxCell id="3" value="Sidebar" style="rectangle;fillColor=#e6e6e6;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="50" y="100" width="120" height="300" as="geometry"/>
        </mxCell>
        <mxCell id="4" value="Main Content" style="rectangle;fillColor=#ffffff;strokeColor=#000000;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="190" y="100" width="560" height="300" as="geometry"/>
        </mxCell>
        <mxCell id="5" value="Footer" style="rectangle;fillColor=#cccccc;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="50" y="420" width="700" height="60" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

        try:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(xml_content)
            return {"status": "success", "template": "wireframe", "path": output_path}
        except Exception as e:
            return {"error": f"Failed to create template: {str(e)}"}

    @staticmethod
    def create_er_diagram_template(output_path: str) -> dict[str, str]:
        """Create a basic Entity-Relationship diagram template."""
        xml_content = """<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net" modified="2026-03-31T00:00:00.000Z" agent="DrawIO MCP" version="1.0">
  <diagram id="diagram1" name="Page-1">
    <mxGraphModel dx="0" dy="0" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="2" value="Users (Entity)" style="rectangle;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="100" y="150" width="150" height="100" as="geometry"/>
        </mxCell>
        <mxCell id="3" value="Orders (Entity)" style="rectangle;whiteSpace=wrap;html=1;" vertex="1" parent="1">
          <mxGeometry x="400" y="150" width="150" height="100" as="geometry"/>
        </mxCell>
        <mxCell id="4" value="1:N" style="edgeStyle=none;html=1;endArrow=ERone;startArrow=ERmany;" edge="1" parent="1" source="2" target="3">
          <mxGeometry width="100" height="100" relative="1" as="geometry">
            <mxPoint x="250" y="200" as="sourcePoint"/>
            <mxPoint x="400" y="200" as="targetPoint"/>
          </mxGeometry>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""

        try:
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(xml_content)
            return {"status": "success", "template": "er_diagram", "path": output_path}
        except Exception as e:
            return {"error": f"Failed to create template: {str(e)}"}

    @staticmethod
    def list_available_templates() -> list[dict[str, str]]:
        """List all available templates."""
        return [
            {
                "name": "flowchart",
                "description": "Basic flowchart with start, process, decision, and end elements",
            },
            {
                "name": "wireframe",
                "description": "UI wireframe with header, sidebar, content, and footer",
            },
            {
                "name": "er_diagram",
                "description": "Entity-Relationship diagram template",
            },
        ]

    @staticmethod
    def create_template(template_name: str, output_path: str) -> dict[str, str]:
        """Create a specific template by name."""
        templates = {
            "flowchart": DiagramTemplates.create_flowchart_template,
            "wireframe": DiagramTemplates.create_wireframe_template,
            "er_diagram": DiagramTemplates.create_er_diagram_template,
        }

        if template_name not in templates:
            return {
                "error": f"Unknown template: {template_name}. Available: {', '.join(templates.keys())}"
            }

        return templates[template_name](output_path)
