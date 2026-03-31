"""MCP Client to create diagrams using the Draw.io MCP server."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, '/Users/pavelaskolskiy/drawio_mcp')

from drawio_mcp.server import create_server
from drawio_mcp.diagram_processor import DrawIOProcessor


async def create_diagram_via_mcp():
    """Create a diagram using the MCP server."""
    
    print("=" * 70)
    print("🎨 Draw.io MCP - First Diagram Creation")
    print("=" * 70)
    
    # Create the MCP server instance
    mcp = create_server()
    print(f"\n✓ MCP Server initialized: {mcp.name}")
    
    # Define output path
    diagram_path = Path.home() / "Desktop" / "my_first_diagram.xml"
    diagram_path.parent.mkdir(parents=True, exist_ok=True)
    
    print(f"\n📍 Output directory: {diagram_path.parent}")
    print(f"📍 Diagram file: {diagram_path.name}")
    
    # Step 1: Create a flowchart template using the tools
    print("\n" + "-" * 70)
    print("Step 1: Creating flowchart diagram from template...")
    print("-" * 70)
    
    # Simulate calling the tool directly
    from drawio_mcp.templates import DiagramTemplates
    
    result = DiagramTemplates.create_template("flowchart", str(diagram_path))
    print(f"\n✓ Creation status: {result['status']}")
    print(f"✓ Template type: {result['template']}")
    print(f"✓ File saved to: {diagram_path}")
    
    # Step 2: Read and inspect the diagram
    print("\n" + "-" * 70)
    print("Step 2: Reading and inspecting the diagram...")
    print("-" * 70)
    
    processor = DrawIOProcessor(str(diagram_path))
    processor.load()
    
    shapes = processor.list_shapes()
    info = processor.get_diagram_info()
    
    print(f"\n📊 Diagram Information:")
    print(f"   Root element: {info.get('root_tag')}")
    print(f"   Total elements: {info.get('elements_count')}")
    if 'title' in info:
        print(f"   Title: {info.get('title')}")
    
    print(f"\n🔷 Shapes in diagram ({len(shapes)} total):")
    for shape in shapes:
        if shape['label']:  # Only show labeled shapes
            print(f"   • {shape['label']} (ID: {shape['id']}, Type: {shape['type']})")
    
    # Step 3: Enhance the diagram by adding custom elements
    print("\n" + "-" * 70)
    print("Step 3: Enhancing diagram with custom elements...")
    print("-" * 70)
    
    processor.create_text_element("Your Custom Node", x=50, y=500, width=150, height=50)
    print("\n✓ Added custom text element: 'Your Custom Node'")
    
    processor.save()
    print("✓ Diagram saved with enhancements")
    
    # Step 4: Export to SVG
    print("\n" + "-" * 70)
    print("Step 4: Exporting diagram to SVG format...")
    print("-" * 70)
    
    svg_path = diagram_path.with_suffix('.svg')
    export_result = processor.export_to_svg(str(svg_path))
    
    print(f"\n✓ Export status: {export_result['status']}")
    print(f"✓ SVG file: {svg_path.name}")
    
    # Step 5: Summary
    print("\n" + "=" * 70)
    print("✅ SUCCESS: Your first diagram has been created!")
    print("=" * 70)
    
    print("\n📁 Files created:")
    print(f"   1. XML (Draw.io format): {diagram_path}")
    print(f"      Size: {diagram_path.stat().st_size} bytes")
    print(f"   2. SVG (Vector format): {svg_path}")
    print(f"      Size: {svg_path.stat().st_size} bytes")
    
    print("\n💡 Next steps:")
    print("   • Open the XML file in Draw.io to edit it visually")
    print("   • Share the SVG file for viewing in any browser")
    print("   • Use the MCP tools to add more elements or create new diagrams")
    
    print("\n🔧 Available MCP Tools:")
    print("   • create_diagram_from_template - Create from templates")
    print("   • read_diagram - Inspect diagram structure")
    print("   • add_text_element - Add text to diagrams")
    print("   • export_diagram - Export to SVG/PNG")
    print("   • get_diagram_shapes - List all shapes")
    print("   • convert_diagram_format - Convert formats")
    
    print("\n" + "=" * 70)


if __name__ == "__main__":
    asyncio.run(create_diagram_via_mcp())
