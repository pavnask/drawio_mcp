#!/usr/bin/env python3
"""
Create a professional ArchiMate-style Business Capability Map
for a global hotel chain with domains, capabilities, value streams, and legend.
"""

import xml.etree.ElementTree as ET
from pathlib import Path
from drawio_mcp.diagram_processor import DrawIOProcessor


def create_hotel_capability_map():
    """Create comprehensive hotel capability map with ArchiMate styling."""
    
    # Create root mxGraphModel
    root = ET.Element("mxGraphModel")
    root.set("dx", "0")
    root.set("dy", "0")
    root.set("grid", "1")
    root.set("gridSize", "10")
    root.set("guides", "1")
    root.set("tooltips", "1")
    root.set("connect", "1")
    root.set("arrows", "1")
    root.set("fold", "1")
    root.set("page", "1")
    root.set("pageScale", "1")
    root.set("pageWidth", "1400")
    root.set("pageHeight", "1000")
    
    root_elem = ET.SubElement(root, "root")
    
    # Default cells
    cell0 = ET.SubElement(root_elem, "mxCell")
    cell0.set("id", "0")
    
    cell1 = ET.SubElement(root_elem, "mxCell")
    cell1.set("id", "1")
    cell1.set("parent", "0")
    
    cell_id = 2
    
    # Title
    title_cell = ET.SubElement(root_elem, "mxCell")
    title_cell.set("id", str(cell_id))
    title_cell.set("value", "Hospitality Target Business Architecture – Capability Map")
    title_cell.set("style", "text;fontSize=20;fontStyle=1;align=center;verticalAlign=top;")
    title_cell.set("vertex", "1")
    title_cell.set("parent", "1")
    geo = ET.SubElement(title_cell, "mxGeometry")
    geo.set("x", "50")
    geo.set("y", "10")
    geo.set("width", "1300")
    geo.set("height", "40")
    geo.set("as", "geometry")
    cell_id += 1
    
    # Define domain colors
    domains = {
        "Guest & Customer": {
            "color": "#E8F4F8",
            "border": "#0099CC",
            "x": 50,
            "y": 70,
            "capabilities": [
                "Guest Experience &\nPersonalization",
                "Reservation &\nBooking",
                "Guest Communication &\nConcierge"
            ]
        },
        "Operations & Property": {
            "color": "#F0F8E8",
            "border": "#00CC00",
            "x": 350,
            "y": 70,
            "capabilities": [
                "Property Operations &\nMaintenance",
                "Housekeeping &\nRoom Management",
                "Food & Beverage\nOperations"
            ]
        },
        "Revenue & Commercial": {
            "color": "#FFF8E8",
            "border": "#FF9900",
            "x": 650,
            "y": 70,
            "capabilities": [
                "Revenue Management &\nDynamic Pricing",
                "Ancillary Services &\nUpselling",
                "Commercial Partnerships"
            ]
        },
        "Support & Enabling": {
            "color": "#F8E8F4",
            "border": "#CC00CC",
            "x": 950,
            "y": 70,
            "capabilities": [
                "Sustainability & ESG",
                "Loyalty & CRM",
                "Data & Analytics"
            ]
        }
    }
    
    # Draw domains and capabilities
    domain_box_height = 280
    capability_width = 90
    capability_height = 70
    
    for domain_name, domain_data in domains.items():
        # Domain header box
        domain_header = ET.SubElement(root_elem, "mxCell")
        domain_header.set("id", str(cell_id))
        domain_header.set("value", domain_name)
        domain_header.set("style", f"rounded=1;fillColor={domain_data['color']};strokeColor={domain_data['border']};strokeWidth=2;fontSize=11;fontStyle=1;align=center;verticalAlign=middle;")
        domain_header.set("vertex", "1")
        domain_header.set("parent", "1")
        geo = ET.SubElement(domain_header, "mxGeometry")
        geo.set("x", str(domain_data['x']))
        geo.set("y", str(domain_data['y']))
        geo.set("width", "280")
        geo.set("height", "30")
        geo.set("as", "geometry")
        cell_id += 1
        
        # Capability boxes
        cap_y_start = domain_data['y'] + 40
        for i, capability in enumerate(domain_data['capabilities']):
            cap = ET.SubElement(root_elem, "mxCell")
            cap.set("id", str(cell_id))
            cap.set("value", capability)
            cap.set("style", f"rounded=1;fillColor=#FFFFFF;strokeColor={domain_data['border']};strokeWidth=1.5;fontSize=10;align=center;verticalAlign=middle;")
            cap.set("vertex", "1")
            cap.set("parent", "1")
            geo = ET.SubElement(cap, "mxGeometry")
            geo.set("x", str(domain_data['x'] + 25))
            geo.set("y", str(cap_y_start + (i * 75)))
            geo.set("width", "230")
            geo.set("height", "65")
            geo.set("as", "geometry")
            cell_id += 1
    
    # Value Stream Arrows
    value_streams = [
        {
            "name": "Pre-arrival",
            "color": "#FF6B6B",
            "y": 420
        },
        {
            "name": "Arrival & Stay",
            "color": "#4ECDC4",
            "y": 470
        },
        {
            "name": "Departure & Post-stay",
            "color": "#FFE66D",
            "y": 520
        }
    ]
    
    for vs in value_streams:
        # Value stream label
        vs_label = ET.SubElement(root_elem, "mxCell")
        vs_label.set("id", str(cell_id))
        vs_label.set("value", vs["name"])
        vs_label.set("style", f"text;fontSize=11;fontStyle=1;fillColor={vs['color']};align=left;verticalAlign=middle;")
        vs_label.set("vertex", "1")
        vs_label.set("parent", "1")
        geo = ET.SubElement(vs_label, "mxGeometry")
        geo.set("x", "20")
        geo.set("y", str(vs['y']))
        geo.set("width", "100")
        geo.set("height", "30")
        geo.set("as", "geometry")
        cell_id += 1
        
        # Arrow line
        arrow = ET.SubElement(root_elem, "mxCell")
        arrow.set("id", str(cell_id))
        arrow.set("value", "")
        arrow.set("style", f"endArrow=block;html=1;rounded=1;strokeColor={vs['color']};strokeWidth=3;exitX=0;exitY=0.5;")
        arrow.set("edge", "1")
        arrow.set("parent", "1")
        arrow.set("source", str(cell_id - 1))
        arrow.set("target", str(cell_id - 1))
        geo = ET.SubElement(arrow, "mxGeometry")
        geo.set("x", "120")
        geo.set("y", str(vs['y']))
        geo.set("width", "1200")
        geo.set("height", "0")
        geo.set("as", "geometry")
        geo.set("relative", "1")
        points = ET.SubElement(geo, "mxPoint")
        points.set("x", "1200")
        points.set("y", "0")
        points.set("as", "targetPoint")
        cell_id += 1
    
    # Legend
    legend_y = 600
    legend_title = ET.SubElement(root_elem, "mxCell")
    legend_title.set("id", str(cell_id))
    legend_title.set("value", "Strategic Priority Legend")
    legend_title.set("style", "text;fontSize=12;fontStyle=1;align=left;verticalAlign=top;")
    legend_title.set("vertex", "1")
    legend_title.set("parent", "1")
    geo = ET.SubElement(legend_title, "mxGeometry")
    geo.set("x", "50")
    geo.set("y", str(legend_y))
    geo.set("width", "200")
    geo.set("height", "25")
    geo.set("as", "geometry")
    cell_id += 1
    
    legend_items = [
        ("Critical", "#FF0000"),
        ("High Priority", "#FF9900"),
        ("Medium", "#FFE66D"),
        ("Enabling", "#4ECDC4")
    ]
    
    for i, (label, color) in enumerate(legend_items):
        # Legend color box
        leg_box = ET.SubElement(root_elem, "mxCell")
        leg_box.set("id", str(cell_id))
        leg_box.set("value", "")
        leg_box.set("style", f"fillColor={color};strokeColor=#000000;")
        leg_box.set("vertex", "1")
        leg_box.set("parent", "1")
        geo = ET.SubElement(leg_box, "mxGeometry")
        geo.set("x", "50")
        geo.set("y", str(legend_y + 35 + (i * 25)))
        geo.set("width", "15")
        geo.set("height", "15")
        geo.set("as", "geometry")
        cell_id += 1
        
        # Legend label
        leg_label = ET.SubElement(root_elem, "mxCell")
        leg_label.set("id", str(cell_id))
        leg_label.set("value", label)
        leg_label.set("style", "text;fontSize=10;align=left;verticalAlign=middle;")
        leg_label.set("vertex", "1")
        leg_label.set("parent", "1")
        geo = ET.SubElement(leg_label, "mxGeometry")
        geo.set("x", "75")
        geo.set("y", str(legend_y + 35 + (i * 25)))
        geo.set("width", "150")
        geo.set("height", "15")
        geo.set("as", "geometry")
        cell_id += 1
    
    # Notes section
    notes = ET.SubElement(root_elem, "mxCell")
    notes.set("id", str(cell_id))
    notes.set("value", "Note: This capability map represents the target business architecture for a modern global hotel chain.\nCapabilities are grouped into 4 domains and organized along 3 value streams.")
    notes.set("style", "text;fontSize=9;align=left;verticalAlign=top;fillColor=#EEEEEE;")
    notes.set("vertex", "1")
    notes.set("parent", "1")
    geo = ET.SubElement(notes, "mxGeometry")
    geo.set("x", "50")
    geo.set("y", "800")
    geo.set("width", "1200")
    geo.set("height", "50")
    geo.set("as", "geometry")
    
    return root


# Create and save the diagram
print("🏨 Creating Professional Hotel Capability Map...")
print("-" * 70)

root = create_hotel_capability_map()

# Save as XML
processor = DrawIOProcessor("hotel_capability_map.xml")
processor.root = root
processor.tree = ET.ElementTree(root)  # Set the tree for proper serialization
processor.save()
print("✓ Saved as XML: hotel_capability_map.xml")

# Create new processor instance and load the file for export
processor2 = DrawIOProcessor("hotel_capability_map.xml")
processor2.load()
result = processor2.export_to_drawio("hotel_capability_map.drawio")

if "error" not in result:
    drawio_size = Path("hotel_capability_map.drawio").stat().st_size
    print(f"✓ Exported to Draw.io: hotel_capability_map.drawio ({drawio_size} bytes)")
    
    # Also export to SVG for web viewing
    processor2.export_to_svg("hotel_capability_map.svg")
    svg_size = Path("hotel_capability_map.svg").stat().st_size
    print(f"✓ Exported to SVG: hotel_capability_map.svg ({svg_size} bytes)")
else:
    print(f"✗ Export error: {result['error']}")

print("\n" + "=" * 70)
print("DIAGRAM DETAILS")
print("=" * 70)

diagram_info = """
Title: Hospitality Target Business Architecture – Capability Map

Structure:
├── 4 Main Domains (color-coded):
│   ├── Guest & Customer (Blue)
│   ├── Operations & Property (Green)
│   ├── Revenue & Commercial (Orange)
│   └── Support & Enabling (Purple)
│
├── Level-2 Capabilities (12 total):
│   ├── Guest Experience & Personalization
│   ├── Reservation & Booking
│   ├── Guest Communication & Concierge
│   ├── Property Operations & Maintenance
│   ├── Housekeeping & Room Management
│   ├── Food & Beverage Operations
│   ├── Revenue Management & Dynamic Pricing
│   ├── Ancillary Services & Upselling
│   ├── Commercial Partnerships
│   ├── Sustainability & ESG
│   ├── Loyalty & CRM
│   └── Data & Analytics
│
├── 3 Value Streams (color-coded horizontal):
│   ├── Pre-arrival (Red arrows)
│   ├── Arrival & Stay (Teal arrows)
│   └── Departure & Post-stay (Yellow arrows)
│
└── Strategic Priority Legend (4 levels)
    ├── Critical (Red)
    ├── High Priority (Orange)
    ├── Medium (Yellow)
    └── Enabling (Teal)
"""

print(diagram_info)

print("=" * 70)
print("✅ Hotel Capability Map Created Successfully!")
print("=" * 70)
print("\nThe diagram is ready to:")
print("  • Open in Draw.io desktop/web application")
print("  • View as SVG in web browsers")
print("  • Further customize and extend")
print("  • Export to additional formats")
