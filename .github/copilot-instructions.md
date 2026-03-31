# Copilot Instructions for DrawIO MCP Server

This project is a Model Context Protocol (MCP) server for Draw.io diagram operations.

## Project Setup Status

- **Language**: Python 3.10+
- **Framework**: FastMCP (MCP SDK)
- **Key Dependencies**: mcp, lxml, pillow

## Development Workflow

### Installation

```bash
# Using uv (recommended)
uv sync

# Or with pip
pip install -e ".[dev]"
```

### Running the Server

```bash
# Development mode
uv run mcp dev drawio_mcp/server.py

# Production mode
python -m drawio_mcp.server
```

### Testing

```bash
# Run tests
pytest tests/

# Run with coverage
pytest --cov=drawio_mcp tests/
```

### Code Quality

```bash
# Format
black drawio_mcp/

# Lint
ruff check drawio_mcp/

# Type check
mypy drawio_mcp/
```

## Key Components

1. **server.py** - Main FastMCP server with tools and resources
2. **diagram_processor.py** - Core Draw.io file handling logic
3. **templates.py** - Built-in diagram templates

## MCP Server Interface

**Tools Provided:**
- `create_diagram_from_template` - Create diagrams from templates
- `read_diagram` - Parse diagram files
- `add_text_element` - Add elements to diagrams
- `export_diagram` - Export to SVG/PNG
- `get_diagram_shapes` - List diagram elements
- `convert_diagram_format` - Convert between formats

**Resources Provided:**
- `drawio://templates` - Available templates
- `drawio://info/{filepath}` - Diagram metadata
- `drawio://content/{filepath}` - Raw XML content

## Resources

- [MCP Documentation](https://modelcontextprotocol.io/)
- [FastMCP Quickstart](https://github.com/modelcontextprotocol/python-sdk#quickstart)
- [Draw.io File Format](https://www.drawio.com/doc/faq/edit-xml)
