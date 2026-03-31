# DrawIO MCP - Quick Start (5 Minutes)

**For experienced developers** who just need to get it running fast.

## 🚀 TL;DR Installation

```bash
# 1. Clone and enter directory
git clone https://github.com/your-username/drawio_mcp.git
cd drawio_mcp

# 2. Setup Python (choose one)
python3 -m venv venv && source venv/bin/activate  # macOS/Linux
# OR
python -m venv venv && venv\Scripts\activate.ps1   # Windows

# 3. Install
pip install -e ".[dev]"

# 4. Verify
pytest tests/

# 5. Run demo
python demo_usage.py
```

## ⚙️ IntelliJ IDEA Setup (2 minutes)

1. **File** → **Open** → Select `drawio_mcp` folder
2. **Preferences** → **Python Interpreter** → Select `venv/bin/python`
3. **Run** → **Edit Configurations** → **+Python**
   - Name: `DrawIO MCP Server`
   - Script: `drawio_mcp/server.py`
   - Working dir: project root
   - Interpreter: your venv
4. **Run** → Select `DrawIO MCP Server` → Click Run ▶️

## 📊 Test It Works

```bash
# All tests pass ✓
pytest tests/

# Creates diagrams ✓
python create_first_diagram.py

# Generates complex diagrams ✓
python create_hotel_capability_map.py
```

## 📁 Key Files

| File | Purpose |
|------|---------|
| `drawio_mcp/server.py` | MCP server (6 tools, 3 resources) |
| `drawio_mcp/diagram_processor.py` | Core diagram engine |
| `tests/diagrams/` | Example diagrams (.drawio, .svg, .xml) |
| `demo_usage.py` | 5 working examples |

## 🎯 First Diagram (30 seconds)

```python
from drawio_mcp.templates import DiagramTemplates

# Create flowchart
DiagramTemplates.create_flowchart_template("my_flow.drawio")
```

Then open `my_flow.drawio` in Draw.io!

## 🔧 Command Cheat Sheet

```bash
# Activate venv
source venv/bin/activate              # macOS/Linux
venv\Scripts\activate.ps1             # Windows

# Run MCP server
python -m drawio_mcp.server

# Run tests
pytest tests/

# Check status
python verify_status.py

# View examples
python demo_usage.py
```

## ✅ You're Done!

Your DrawIO MCP server is running. Next:
- Open diagrams in [Draw.io](https://draw.io)
- Customize templates in `drawio_mcp/templates.py`
- Add to your AI assistant workflows
- Read full guide: `INTELLIJ_SETUP_GUIDE.md`

---

**Questions?** See `INTELLIJ_SETUP_GUIDE.md` Troubleshooting section.
