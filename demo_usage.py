#!/usr/bin/env python3
"""
Demo: Using the DrawIO MCP Server programmatically.
Shows how to use the MCP tools directly without the server wrapper.
"""

from pathlib import Path
from drawio_mcp.diagram_processor import DrawIOProcessor
from drawio_mcp.templates import DiagramTemplates

print("\n" + "=" * 70)
print("DRAWIO MCP SERVER - USAGE EXAMPLES")
print("=" * 70)

# Example 1: Create a diagram from a template
print("\n\n📋 EXAMPLE 1: Create Diagram from Template")
print("-" * 70)

output_path = "example_diagram.xml"
result = DiagramTemplates.create_flowchart_template(output_path)

if "error" not in result:
    print(f"✓ Created template diagram: {output_path}")
    print(f"  Template type: Flowchart")
    file_size = Path(output_path).stat().st_size
    print(f"  File size: {file_size} bytes")
else:
    print(f"✗ Error creating template: {result['error']}")

# Example 2: Load and inspect a diagram
print("\n\n🔍 EXAMPLE 2: Load and Inspect Diagram")
print("-" * 70)

diagram_path = "tests/diagrams/order_process_diagram.drawio"
processor = DrawIOProcessor(diagram_path)
result = processor.load()

if "error" not in result:
    print(f"✓ Loaded diagram: {diagram_path}")
    
    shapes = processor.list_shapes()
    print(f"✓ Found {len(shapes)} elements:")
    
    for i, shape in enumerate(shapes[:5], 1):
        shape_id = shape.get("id", "?")
        shape_value = shape.get("value", "[container]")
        shape_type = shape.get("vertex", shape.get("edge", "link"))
        print(f"  {i}. ID={shape_id}: {shape_value} (type: {shape_type})")
    
    if len(shapes) > 5:
        print(f"  ... and {len(shapes) - 5} more elements")

# Example 3: Add elements to a diagram
print("\n\n➕ EXAMPLE 3: Add Elements to Diagram")
print("-" * 70)

processor = DrawIOProcessor(output_path)
processor.load()

# Add a new text element
processor.create_text_element(
    text="New Step",
    x=200,
    y=300,
    width=120,
    height=50
)

processor.save()
print(f"✓ Added text element to diagram")
processor.load()
shapes = processor.list_shapes()
print(f"✓ Diagram now has {len(shapes)} elements")

# Example 4: Export to different formats
print("\n\n💾 EXAMPLE 4: Export Diagram to Multiple Formats")
print("-" * 70)

processor = DrawIOProcessor("tests/diagrams/order_process_diagram.drawio")
processor.load()

formats = {
    "svg": "example_diagram.svg",
    "drawio": "example_diagram.drawio"
}

for fmt, filename in formats.items():
    if fmt == "svg":
        result = processor.export_to_svg(filename)
    else:
        result = processor.export_to_drawio(filename)
    
    if "error" not in result:
        size = Path(filename).stat().st_size
        print(f"✓ Exported to {fmt.upper()}: {filename} ({size} bytes)")
    else:
        print(f"✗ Export failed: {result['error']}")

# Example 5: Using Text-to-Diagram Converter
print("\n\n🎨 EXAMPLE 5: Convert Text Description to Diagram")
print("-" * 70)

from text_to_diagram import TextToDiagramConverter

converter = TextToDiagramConverter()

# Parse a process description
description = "Start -> Customer Places Order -> System Validates -> Payment Processing -> Shipment -> Delivery -> End"
elements = converter.parse_description(description)

print(f"✓ Parsed description with {len(elements)} steps:")
for i, element in enumerate(elements, 1):
    element_type = element.get('type', 'process')
    label = element.get('label', '[unknown]')
    print(f"  {i}. {label} (type: {element_type})")

# Create diagram from description
result = converter.create_diagram_from_description(description, "text_flow_diagram.xml")

if "error" not in result:
    # Export to drawio format
    processor = DrawIOProcessor("text_flow_diagram.xml")
    processor.load()
    processor.export_to_drawio("text_flow_diagram.drawio")
    size = Path("text_flow_diagram.drawio").stat().st_size
    print(f"\n✓ Created diagram: text_flow_diagram.drawio ({size} bytes)")

# Summary
print("\n\n" + "=" * 70)
print("EXAMPLES COMPLETED")
print("=" * 70)

print("""
✅ Key Takeaways:

1. DrawIOProcessor: Core class for all diagram operations
   - load(): Parse existing diagrams
   - save(): Persist changes
   - create_text_element(): Add shapes
   - export_to_*(): Convert formats

2. DiagramTemplates: Pre-built starting points
   - create_flowchart_template()
   - create_wireframe_template()
   - create_er_diagram_template()

3. TextToDiagramConverter: NLP-based diagram generation
   - parse_text_flow(): Extract elements from descriptions
   - create_flowchart_from_elements(): Build diagrams

4. Export Formats
   - .drawio (native Draw.io format)
   - .svg (web viewable)
   - .xml (mxGraphModel format)

📚 All diagrams use Draw.io compatible XML structure with:
   - Proper <mxfile> wrapper
   - host="app.diagrams.net" attribute
   - Correctly nested <root> elements
   - Valid mxCell element references

Ready for production diagram manipulation! 🚀
""")

print("=" * 70 + "\n")

# Cleanup example files (optional)
import os
for f in ["example_diagram.xml", "example_diagram.svg", "example_diagram.drawio", "text_flow_diagram.xml", "text_flow_diagram.drawio"]:
    if os.path.exists(f):
        os.remove(f)
print("(Cleaned up example files)")
