# Draw.io MCP Server

A Model Context Protocol (MCP) server for reading, creating, manipulating, and exporting Draw.io diagrams.

## Features

- **Read Diagrams**: Parse and inspect Draw.io XML files
- **Create Diagrams**: Generate diagrams from built-in templates
- **Manipulate Diagrams**: Add text elements and modify existing diagrams
- **Format Conversion**: Convert between XML, SVG, and PNG formats
- **Diagram Templates**: Quick-start templates for flowcharts, wireframes, and ER diagrams
- **Diagram Analysis**: List and analyze shapes/elements in diagrams

## Installation

### Prerequisites

- Python 3.10 or higher
- pip or uv (recommended)

### Setup with uv (Recommended)

```bash
# Initialize with uv
uv sync

# Or install dependencies directly
uv add "mcp[cli]" lxml pillow python-dotenv
```

### Setup with pip

```bash
pip install -r requirements.txt
```

## Usage

### Running the Server

#### Direct Execution (Development)

```bash
python -m drawio_mcp.server
```

#### Using MCP CLI

```bash
# Development mode with auto-reload
uv run mcp dev drawio_mcp/server.py

# Production mode
uv run mcp run drawio_mcp/server.py
```

#### With Claude Desktop

Add to your Claude Desktop configuration:

```bash
uv run mcp install drawio_mcp/server.py --name "DrawIO Server"
```

### Available Tools

The server provides the following tools:

1. **create_diagram_from_template** - Create a new diagram from a template
   - Templates: `flowchart`, `wireframe`, `er_diagram`

2. **read_diagram** - Read and parse a diagram file
   - Returns: shapes, elements, and metadata

3. **add_text_element** - Add text elements to a diagram
   - Parameters: text, x, y, width, height

4. **export_diagram** - Export diagram to different formats
   - Formats: `svg`, `png`

5. **get_diagram_shapes** - List all shapes in a diagram

6. **convert_diagram_format** - Convert between formats
   - Formats: `xml`, `svg`, `png`

### Available Resources

1. **drawio://templates** - List available diagram templates
2. **drawio://info/{filepath}** - Get diagram information
3. **drawio://content/{filepath}** - Read raw diagram XML content

## Examples

### Create a Flowchart Template

```python
# Using the MCP client
result = await session.call_tool("create_diagram_from_template", {
    "template_name": "flowchart",
    "output_path": "/tmp/my_flowchart.xml"
})
```

### Read a Diagram

```python
result = await session.call_tool("read_diagram", {
    "filepath": "/path/to/diagram.xml"
})
```

### Export to SVG

```python
result = await session.call_tool("export_diagram", {
    "filepath": "/path/to/diagram.xml",
    "output_format": "svg"
})
```

## Project Structure

```
drawio_mcp/
├── __init__.py           # Package initialization
├── server.py             # Main FastMCP server
├── diagram_processor.py   # Core diagram processing logic
└── templates.py          # Built-in diagram templates

tests/                     # Unit tests
README.md                  # This file
pyproject.toml            # Project configuration
```

## Configuration

Environment variables:
- `DEBUG`: Set to `1` to enable debug logging
- `MCP_LOG_LEVEL`: Control logging level (default: INFO)

## Development

### Running Tests

```bash
pytest tests/

# With coverage
pytest --cov=drawio_mcp tests/
```

### Code Quality

```bash
# Format code
black drawio_mcp/

# Lint
ruff check drawio_mcp/

# Type checking
mypy drawio_mcp/
```

## Limitations

- PNG/image export creates placeholder SVG-based images
- Full rasterization requires external tools or mxGraph library
- Complex diagram operations may require direct XML manipulation

## Future Enhancements

- [ ] Full image export with mxGraph integration
- [ ] Diagram validation and linting
- [ ] Collaboration features
- [ ] Database diagram templates
- [ ] Mermaid/PlantUML import

## License

MIT License - See LICENSE file for details

## Resources

- [Model Context Protocol Documentation](https://modelcontextprotocol.io/)
- [Python SDK GitHub](https://github.com/modelcontextprotocol/python-sdk)
- [Draw.io Documentation](https://www.drawio.com/doc/)
