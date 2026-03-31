#!/usr/bin/env python3
"""Convert all XML diagrams to .drawio format."""

from pathlib import Path
from drawio_mcp.diagram_processor import DrawIOProcessor

test_dir = Path('tests/diagrams')

# Convert all XML files to .drawio format
xml_files = [f for f in test_dir.glob('*.xml')]

print('Converting diagrams to mxfile format...\n')
for xml_file in sorted(xml_files):
    try:
        processor = DrawIOProcessor(str(xml_file))
        processor.load()  # Load the file first!
        drawio_file = xml_file.with_suffix('.drawio')
        result = processor.export_to_drawio(str(drawio_file))
        if 'error' in result:
            print(f'✗ {xml_file.name}: {result["error"]}')
        else:
            size = drawio_file.stat().st_size
            print(f'✓ {xml_file.name} → {drawio_file.name} ({size} bytes)')
    except Exception as e:
        print(f'✗ Error converting {xml_file.name}: {e}')

# List all drawio files
print('\nAll .drawio files in tests/diagrams:')
for f in sorted(test_dir.glob('*.drawio')):
    size = f.stat().st_size
    print(f'  • {f.name} ({size} bytes)')
