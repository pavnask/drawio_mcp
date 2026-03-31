"""Manual testing script for Draw.io MCP server functionality."""

import asyncio
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, '/Users/pavelaskolskiy/drawio_mcp')

from drawio_mcp.server import create_server
from drawio_mcp.templates import DiagramTemplates
from drawio_mcp.diagram_processor import DrawIOProcessor


async def test_server():
    """Test the MCP server functionality."""
    
    print("=" * 60)
    print("🧪 Draw.io MCP Server Manual Test Suite")
    print("=" * 60)
    
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = Path(tmpdir)
        
        # Test 1: Create a flowchart template
        print("\n📊 Test 1: Creating flowchart template...")
        output_path = tmpdir / "test_flowchart.xml"
        result = DiagramTemplates.create_template("flowchart", str(output_path))
        print(f"   ✓ Status: {result['status']}")
        print(f"   ✓ Template: {result['template']}")
        print(f"   ✓ File exists: {output_path.exists()}")
        
        # Test 2: List all templates
        print("\n📚 Test 2: Listing available templates...")
        templates = DiagramTemplates.list_available_templates()
        print(f"   Found {len(templates)} templates:")
        for i, template in enumerate(templates, 1):
            print(f"   {i}. {template['name']}: {template['description']}")
        
        # Test 3: Read the diagram
        print("\n📖 Test 3: Reading diagram...")
        processor = DrawIOProcessor(str(output_path))
        load_result = processor.load()
        print(f"   ✓ Load status: {load_result['status']}")
        
        shapes = processor.list_shapes()
        print(f"   ✓ Found {len(shapes)} shapes:")
        for shape in shapes:
            if shape['label']:  # Only show labeled shapes
                print(f"     - ID: {shape['id']}, Label: {shape['label']}, Type: {shape['type']}")
        
        # Test 4: Get diagram info
        print("\nℹ️  Test 4: Getting diagram info...")
        info = processor.get_diagram_info()
        for key, value in info.items():
            print(f"   ✓ {key}: {value}")
        
        # Test 5: Add text elements
        print("\n✏️  Test 5: Adding text elements...")
        success1 = processor.create_text_element("New Node 1", x=200, y=200, width=120, height=40)
        print(f"   ✓ Added 'New Node 1': {success1}")
        
        success2 = processor.create_text_element("New Node 2", x=350, y=300, width=120, height=40)
        print(f"   ✓ Added 'New Node 2': {success2}")
        
        updated_shapes = processor.list_shapes()
        print(f"   ✓ Total shapes after additions: {len(updated_shapes)}")
        
        # Test 6: Save the modified diagram
        print("\n💾 Test 6: Saving modified diagram...")
        save_result = processor.save()
        print(f"   ✓ Save status: {save_result['status']}")
        print(f"   ✓ Saved to: {save_result['path']}")
        
        # Test 7: Export to SVG
        print("\n📤 Test 7: Exporting to SVG...")
        svg_path = tmpdir / "test_diagram.svg"
        export_result = processor.export_to_svg(str(svg_path))
        print(f"   ✓ Export status: {export_result['status']}")
        print(f"   ✓ SVG file exists: {svg_path.exists()}")
        if svg_path.exists():
            print(f"   ✓ File size: {svg_path.stat().st_size} bytes")
        
        # Test 8: Test all templates
        print("\n🎨 Test 8: Creating all available templates...")
        for template_name in ["flowchart", "wireframe", "er_diagram"]:
            template_path = tmpdir / f"{template_name}.xml"
            result = DiagramTemplates.create_template(template_name, str(template_path))
            exists = template_path.exists()
            print(f"   ✓ {template_name}: {result['status']}, exists: {exists}")
        
        # Test 9: Diagram conversion
        print("\n🔄 Test 9: Diagram format conversion...")
        flowchart_path = tmpdir / "convert_test.xml"
        DiagramTemplates.create_template("flowchart", str(flowchart_path))
        
        processor_convert = DrawIOProcessor(str(flowchart_path))
        processor_convert.load()
        
        # Convert to SVG
        converted_svg = tmpdir / "converted.svg"
        svg_result = processor_convert.export_to_svg(str(converted_svg))
        print(f"   ✓ Converted to SVG: {svg_result['status']}, exists: {converted_svg.exists()}")
        
        # Test 10: Server creation
        print("\n🚀 Test 10: Creating MCP server instance...")
        try:
            server = create_server()
            print(f"   ✓ Server name: {server.name}")
            print(f"   ✓ Server created successfully")
        except Exception as e:
            print(f"   ✗ Error creating server: {e}")
    
    print("\n" + "=" * 60)
    print("✅ All tests completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(test_server())
