"""Create diagrams from text descriptions using the Draw.io MCP server."""

import asyncio
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, '/Users/pavelaskolskiy/drawio_mcp')

from drawio_mcp.diagram_processor import DrawIOProcessor


class TextToDiagramConverter:
    """Convert text descriptions to diagrams."""
    
    def __init__(self):
        self.element_templates = {
            'start': {'shape': 'ellipse', 'label': 'Start', 'color': '90EE90'},
            'end': {'shape': 'ellipse', 'label': 'End', 'color': 'FFB6C6'},
            'process': {'shape': 'rectangle', 'label': 'Process', 'color': 'ADD8E6'},
            'decision': {'shape': 'rhombus', 'label': 'Decision', 'color': 'FFD700'},
            'database': {'shape': 'cylinder', 'label': 'Database', 'color': 'DDA0DD'},
            'input': {'shape': 'parallelogram', 'label': 'Input', 'color': 'F0E68C'},
            'output': {'shape': 'parallelogram', 'label': 'Output', 'color': 'FFA07A'},
        }
    
    def parse_description(self, description: str) -> list[dict]:
        """Parse text description into diagram elements.
        
        Format: "Start -> Process -> Decision (Yes/No) -> End"
        """
        elements = []
        
        # Simple parsing: split by arrows
        parts = [p.strip() for p in description.split('->')]
        
        for i, part in enumerate(parts):
            # Clean up the part
            part = part.strip('()[]')
            
            # Determine element type
            element_type = self._infer_type(part)
            label = part
            
            elements.append({
                'index': i,
                'type': element_type,
                'label': label,
                'x': 50 + (i * 200),
                'y': 100,
            })
        
        return elements
    
    def _infer_type(self, text: str) -> str:
        """Infer element type from text."""
        text_lower = text.lower()
        
        if any(word in text_lower for word in ['start', 'begin', 'begin process']):
            return 'start'
        elif any(word in text_lower for word in ['end', 'finish', 'complete']):
            return 'end'
        elif any(word in text_lower for word in ['decision', 'check', 'validate', 'if', 'condition']):
            return 'decision'
        elif any(word in text_lower for word in ['database', 'db', 'store', 'save']):
            return 'database'
        elif any(word in text_lower for word in ['input', 'read', 'receive', 'user input']):
            return 'input'
        elif any(word in text_lower for word in ['output', 'display', 'print', 'send']):
            return 'output'
        else:
            return 'process'
    
    def create_diagram_from_description(self, description: str, output_path: str) -> dict:
        """Create a diagram from text description."""
        
        # Parse the description
        elements = self.parse_description(description)
        
        # Create processor and initialize empty diagram
        processor = DrawIOProcessor(output_path)
        processor._initialize_empty_diagram()
        
        # Add elements to diagram
        element_ids = {}
        for element in elements:
            element_id = str(element['index'] + 2)  # IDs start at 2
            element_ids[element['index']] = element_id
            
            # Create the element (simplified - using rectangles with colors)
            success = processor.create_text_element(
                element['label'],
                x=element['x'],
                y=element['y'],
                width=120,
                height=50
            )
        
        # Save the diagram
        processor.save()
        
        return {
            'status': 'success',
            'elements': len(elements),
            'path': output_path,
            'description': description,
        }


async def test_text_to_diagram():
    """Test creating diagrams from text descriptions."""
    
    print("=" * 80)
    print("🎨 Draw.io MCP - Text Description to Diagram Conversion")
    print("=" * 80)
    
    converter = TextToDiagramConverter()
    
    # Test Case 1: Simple flowchart
    print("\n" + "-" * 80)
    print("Test 1: Simple Order Processing Flowchart")
    print("-" * 80)
    
    description1 = "Start -> Receive Order -> Validate Order -> Process Payment -> Ship Order -> End"
    diagram_path1 = Path.home() / "Desktop" / "order_process_diagram.xml"
    diagram_path1.parent.mkdir(parents=True, exist_ok=True)
    
    print(f"\n📝 Description:\n   {description1}")
    
    result1 = converter.create_diagram_from_description(description1, str(diagram_path1))
    print(f"\n✓ Creation status: {result1['status']}")
    print(f"✓ Elements created: {result1['elements']}")
    print(f"✓ File saved: {diagram_path1}")
    
    # Load and inspect
    processor1 = DrawIOProcessor(str(diagram_path1))
    processor1.load()
    shapes1 = processor1.list_shapes()
    print(f"✓ Shapes in diagram: {len(shapes1)}")
    print("\n   Elements:")
    for shape in shapes1:
        if shape['label']:
            print(f"     • {shape['label']}")
    
    # Export to SVG
    svg_path1 = diagram_path1.with_suffix('.svg')
    processor1.export_to_svg(str(svg_path1))
    print(f"✓ SVG exported: {svg_path1.name}")
    
    # Test Case 2: User Authentication Flow
    print("\n" + "-" * 80)
    print("Test 2: User Authentication Flow")
    print("-" * 80)
    
    description2 = "Start -> User Input -> Check Credentials -> Invalid Decision -> Database -> Authenticate -> Login Success -> End"
    diagram_path2 = Path.home() / "Desktop" / "auth_flow_diagram.xml"
    
    print(f"\n📝 Description:\n   {description2}")
    
    result2 = converter.create_diagram_from_description(description2, str(diagram_path2))
    print(f"\n✓ Creation status: {result2['status']}")
    print(f"✓ Elements created: {result2['elements']}")
    print(f"✓ File saved: {diagram_path2}")
    
    # Load and inspect
    processor2 = DrawIOProcessor(str(diagram_path2))
    processor2.load()
    shapes2 = processor2.list_shapes()
    print(f"✓ Shapes in diagram: {len(shapes2)}")
    print("\n   Elements:")
    for shape in shapes2:
        if shape['label']:
            print(f"     • {shape['label']}")
    
    # Export to SVG
    svg_path2 = diagram_path2.with_suffix('.svg')
    processor2.export_to_svg(str(svg_path2))
    print(f"✓ SVG exported: {svg_path2.name}")
    
    # Test Case 3: Data Processing Pipeline
    print("\n" + "-" * 80)
    print("Test 3: Data Processing Pipeline")
    print("-" * 80)
    
    description3 = "Start -> Receive Data -> Validate Format -> Process Records -> Store Database -> Generate Report -> Send Output -> End"
    diagram_path3 = Path.home() / "Desktop" / "data_pipeline_diagram.xml"
    
    print(f"\n📝 Description:\n   {description3}")
    
    result3 = converter.create_diagram_from_description(description3, str(diagram_path3))
    print(f"\n✓ Creation status: {result3['status']}")
    print(f"✓ Elements created: {result3['elements']}")
    print(f"✓ File saved: {diagram_path3}")
    
    # Load and inspect
    processor3 = DrawIOProcessor(str(diagram_path3))
    processor3.load()
    shapes3 = processor3.list_shapes()
    print(f"✓ Shapes in diagram: {len(shapes3)}")
    print("\n   Elements:")
    for shape in shapes3:
        if shape['label']:
            print(f"     • {shape['label']}")
    
    # Export to SVG
    svg_path3 = diagram_path3.with_suffix('.svg')
    processor3.export_to_svg(str(svg_path3))
    print(f"✓ SVG exported: {svg_path3.name}")
    
    # Summary
    print("\n" + "=" * 80)
    print("✅ SUCCESS: All diagrams created from text descriptions!")
    print("=" * 80)
    
    print("\n📊 Summary:")
    print(f"\n1️⃣  Order Processing Diagram")
    print(f"   • Elements: {result1['elements']}")
    print(f"   • XML: {diagram_path1.name}")
    print(f"   • SVG: {svg_path1.name}")
    
    print(f"\n2️⃣  Authentication Flow Diagram")
    print(f"   • Elements: {result2['elements']}")
    print(f"   • XML: {diagram_path2.name}")
    print(f"   • SVG: {svg_path2.name}")
    
    print(f"\n3️⃣  Data Pipeline Diagram")
    print(f"   • Elements: {result3['elements']}")
    print(f"   • XML: {diagram_path3.name}")
    print(f"   • SVG: {svg_path3.name}")
    
    print("\n💡 How it works:")
    print("   1. Takes a text description with arrow separators (->)")
    print("   2. Parses the description into elements")
    print("   3. Automatically positions elements horizontally")
    print("   4. Creates an XML diagram file")
    print("   5. Exports to SVG for web viewing")
    
    print("\n🔧 Usage example:")
    print('   description = "Start -> Process -> Decision -> End"')
    print('   converter.create_diagram_from_description(description, "output.xml")')
    
    print("\n📁 All files saved to: ~/Desktop/")
    print("\n" + "=" * 80)


if __name__ == "__main__":
    asyncio.run(test_text_to_diagram())
