"""Convert existing XML diagrams to proper Draw.io mxfile format."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, '/Users/pavelaskolskiy/drawio_mcp')

from drawio_mcp.templates import DiagramTemplates


def convert_diagrams_to_drawio():
    """Convert all diagrams in tests/diagrams to proper Draw.io format."""
    
    diagram_dir = Path('/Users/pavelaskolskiy/drawio_mcp/tests/diagrams')
    
    print("=" * 70)
    print("🔄 Converting diagrams to Draw.io format (.drawio)")
    print("=" * 70)
    
    # Get all XML files
    xml_files = list(diagram_dir.glob('*.xml'))
    
    print(f"\nFound {len(xml_files)} XML files to convert:\n")
    
    for xml_file in xml_files:
        print(f"📄 Processing: {xml_file.name}")
        
        try:
            # Parse the existing XML
            tree = ET.parse(xml_file)
            root = tree.getroot()
            
            # Check if already wrapped in mxfile
            if root.tag == 'mxfile':
                print(f"   ✓ Already in mxfile format, skipping")
                continue
            
            # Create new mxfile wrapper
            mxfile = ET.Element('mxfile')
            mxfile.set('host', 'app.diagrams.net')
            mxfile.set('modified', '2026-03-31T00:00:00.000Z')
            mxfile.set('agent', 'DrawIO MCP Server')
            mxfile.set('version', '1.0')
            
            diagram = ET.SubElement(mxfile, 'diagram')
            diagram.set('id', 'diagram1')
            diagram.set('name', 'Page-1')
            
            # Move the mxGraphModel into the diagram
            diagram.append(root)
            
            # Save as .drawio file
            drawio_file = xml_file.with_suffix('.drawio')
            new_tree = ET.ElementTree(mxfile)
            new_tree.write(drawio_file, encoding='utf-8', xml_declaration=True)
            
            print(f"   ✓ Converted to: {drawio_file.name}")
            
        except Exception as e:
            print(f"   ✗ Error: {e}")
    
    # Create new diagrams with proper format
    print(f"\n{'─' * 70}")
    print("📝 Creating new diagrams with proper format:\n")
    
    diagrams_to_create = [
        ('flowchart', 'flowchart_template.drawio'),
        ('wireframe', 'wireframe_template.drawio'),
        ('er_diagram', 'er_diagram_template.drawio'),
    ]
    
    for template_name, filename in diagrams_to_create:
        output_path = diagram_dir / filename
        result = DiagramTemplates.create_template(template_name, str(output_path))
        
        if result['status'] == 'success':
            print(f"✓ Created: {filename}")
        else:
            print(f"✗ Failed: {filename} - {result.get('error', 'Unknown error')}")
    
    print("\n" + "=" * 70)
    print("✅ Conversion complete!")
    print("=" * 70)
    
    print("\nFiles in tests/diagrams:")
    for file in sorted(diagram_dir.glob('*')):
        size = file.stat().st_size
        print(f"  • {file.name} ({size} bytes)")


if __name__ == "__main__":
    convert_diagrams_to_drawio()
