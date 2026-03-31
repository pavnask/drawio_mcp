# DrawIO MCP Server - IntelliJ IDEA Setup Guide

Complete step-by-step guide to install and configure the DrawIO MCP (Model Context Protocol) server in JetBrains IntelliJ IDEA with AI assistant integration.

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step 1: Clone/Setup DrawIO MCP Repository](#step-1-clone-setup-drawio-mcp-repository)
3. [Step 2: Configure Python Environment](#step-2-configure-python-environment)
4. [Step 3: Install Dependencies](#step-3-install-dependencies)
5. [Step 4: Create MCP Configuration](#step-4-create-mcp-configuration)
6. [Step 5: Configure IntelliJ IDEA](#step-5-configure-intellij-idea)
7. [Step 6: Test the Integration](#step-6-test-the-integration)
8. [Step 7: Verify MCP Connection](#step-7-verify-mcp-connection)
9. [Troubleshooting](#troubleshooting)
10. [Next Steps](#next-steps)

---

## Prerequisites

Before you begin, ensure you have the following installed:

### Required Software
- **IntelliJ IDEA** (2023.2 or later)
  - Community Edition or Professional Edition
  - Download from: https://www.jetbrains.com/idea/

- **Python** (3.10 or later)
  - Check version: `python --version` or `python3 --version`
  - Download from: https://www.python.org/

- **pip** (Python package manager)
  - Usually comes with Python
  - Check version: `pip --version`

- **uv** (Optional but recommended - faster Python package manager)
  - Install: `pip install uv`
  - Or: `brew install uv` (on macOS)

- **Git** (for cloning the repository)
  - Download from: https://git-scm.com/

### System Requirements
- **macOS**: 10.15+
- **Linux**: Ubuntu 18.04+, Fedora 30+, or equivalent
- **Windows**: Windows 10/11 with PowerShell or WSL2
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 2GB free space

---

## Step 1: Clone/Setup DrawIO MCP Repository

### Option A: Clone from GitHub (Recommended)

1. **Open a terminal/command prompt**
   - macOS/Linux: Open Terminal
   - Windows: Open PowerShell or Command Prompt

2. **Navigate to your projects directory**
   ```bash
   cd ~/Projects  # or your preferred location
   # or on Windows:
   cd C:\Users\YourUsername\Documents\Projects
   ```

3. **Clone the DrawIO MCP repository**
   ```bash
   git clone https://github.com/your-username/drawio_mcp.git
   cd drawio_mcp
   ```

4. **Verify the repository structure**
   ```bash
   ls -la
   ```
   You should see:
   ```
   drawio_mcp/          # Main package
   tests/               # Test files
   pyproject.toml       # Project configuration
   README.md            # Documentation
   ...
   ```

### Option B: Use Existing Project

If you already have the DrawIO MCP project:
1. Note the full path to the project directory
2. You'll need this path in later steps

---

## Step 2: Configure Python Environment

### For macOS/Linux Users

1. **Create a virtual environment**
   ```bash
   cd ~/Projects/drawio_mcp
   python3 -m venv venv
   ```

2. **Activate the virtual environment**
   ```bash
   source venv/bin/activate
   ```
   
   You should see `(venv)` prefix in your terminal

3. **Upgrade pip**
   ```bash
   pip install --upgrade pip
   ```

### For Windows Users

1. **Create a virtual environment**
   ```powershell
   cd C:\Users\YourUsername\Documents\Projects\drawio_mcp
   python -m venv venv
   ```

2. **Activate the virtual environment**
   ```powershell
   venv\Scripts\Activate.ps1
   ```
   
   If you get a permissions error, run PowerShell as Administrator
   
   Or use Command Prompt:
   ```cmd
   venv\Scripts\activate.bat
   ```

3. **Upgrade pip**
   ```bash
   pip install --upgrade pip
   ```

### Verify Environment Setup

Run this command to confirm:
```bash
which python  # macOS/Linux
# or
where python  # Windows
```

You should see the path pointing to your `venv` directory.

---

## Step 3: Install Dependencies

### Using pip

1. **Install project dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

   This installs:
   - Core dependencies: `mcp`, `lxml`, `pillow`
   - Development dependencies: `pytest`, `black`, `ruff`, `mypy`

2. **Verify installation**
   ```bash
   python -c "import mcp; print('MCP installed successfully')"
   python -c "import lxml; print('lxml installed successfully')"
   ```

### Using uv (Faster Alternative)

1. **If you prefer uv**, install dependencies with:
   ```bash
   uv sync
   ```

2. **Activate the environment created by uv**
   ```bash
   source .venv/bin/activate  # macOS/Linux
   # or
   .venv\Scripts\activate.ps1  # Windows
   ```

---

## Step 4: Create MCP Configuration

### Create IntelliJ MCP Configuration File

1. **In your project root directory, create a new file**
   ```
   .idea/mcp.json
   ```

2. **Open the file and add the following configuration**
   ```json
   {
     "mcpServers": {
       "drawio": {
         "command": "python",
         "args": ["-m", "drawio_mcp.server"],
         "env": {
           "PYTHONUNBUFFERED": "1"
         },
         "disabled": false,
         "alwaysAllow": []
       }
     }
   }
   ```

3. **Save the file**

### Alternative: Using Environment Variables

Create a `.env` file in the project root (optional):
```bash
MCP_SERVER=drawio_mcp.server
PYTHONUNBUFFERED=1
```

---

## Step 5: Configure IntelliJ IDEA

### 5.1 Open Project in IntelliJ IDEA

1. **Launch IntelliJ IDEA**

2. **Open the project**
   - Click **File** → **Open**
   - Navigate to your `drawio_mcp` directory
   - Click **Open**

3. **Trust the project**
   - If prompted, click **Trust Project**

### 5.2 Configure Python Interpreter

1. **Open Project Settings**
   - macOS: **IntelliJ IDEA** → **Preferences**
   - Windows/Linux: **File** → **Settings**

2. **Navigate to Python Interpreter**
   - **Project: drawio_mcp** → **Python Interpreter**

3. **Select the Virtual Environment**
   - Click the gear icon ⚙️
   - Select **Add**
   - Select **Add Local Environment**
   - Choose **Existing Interpreter**

4. **Point to Your Virtual Environment**
   - macOS/Linux: `~/Projects/drawio_mcp/venv/bin/python`
   - Windows: `C:\Users\YourUsername\Documents\Projects\drawio_mcp\venv\Scripts\python.exe`

5. **Click OK** to save

### 5.3 Configure Run Configurations

1. **Open Run Configuration**
   - Click menu **Run** → **Edit Configurations**

2. **Add New Python Configuration**
   - Click **+** → **Python**
   - Name: `DrawIO MCP Server`

3. **Configure the Server**
   - **Script path**: `/path/to/drawio_mcp/drawio_mcp/server.py`
   - **Working directory**: `/path/to/drawio_mcp`
   - **Python interpreter**: Select your virtual environment
   - **Environment variables**: `PYTHONUNBUFFERED=1`

4. **Click OK**

---

## Step 6: Test the Integration

### 6.1 Run Basic Tests

1. **Open terminal in IntelliJ**
   - Click **View** → **Tool Windows** → **Terminal**

2. **Run the test suite**
   ```bash
   pytest tests/
   ```
   
   Expected output:
   ```
   ============== test session starts ==============
   ...
   ============== 10 passed in X.XXs ==============
   ```

3. **Verify core functionality**
   ```bash
   python tests/test_manual.py
   ```

### 6.2 Test Diagram Creation

1. **Create a test diagram**
   ```bash
   python create_first_diagram.py
   ```

2. **Verify output**
   ```bash
   ls -lh my_first_diagram.*
   ```

3. **Check the diagram file**
   ```bash
   file my_first_diagram.drawio
   ```

---

## Step 7: Verify MCP Connection

### 7.1 Check MCP Server Health

1. **In IntelliJ Terminal, run**
   ```bash
   python -c "from drawio_mcp.server import app; print('MCP Server imported successfully')"
   ```

2. **Start the MCP server**
   ```bash
   python -m drawio_mcp.server
   ```
   
   You should see:
   ```
   INFO: MCP Server started
   INFO: Listening on stdio
   ```

3. **Press Ctrl+C** to stop the server

### 7.2 Verify All Tools Load

1. **In a new terminal tab, run**
   ```bash
   python demo_usage.py
   ```

2. **Check for success output**
   ```
   ✓ Created template diagram
   ✓ Loaded diagram
   ✓ Added text element
   ✓ Exported to SVG
   ✓ Exported to DRAWIO
   ```

---

## Troubleshooting

### Issue 1: Python Not Found

**Symptom**: `python: command not found` or `python is not recognized`

**Solution**:
1. Verify Python installation: `python --version`
2. Add Python to PATH (Windows):
   - Control Panel → System → Advanced → Environment Variables
   - Add Python installation directory to PATH
3. Restart IntelliJ after PATH changes

### Issue 2: Virtual Environment Not Activating

**Symptom**: `(venv)` prefix doesn't appear in terminal

**Solution**:
1. Check venv exists: `ls venv` or `dir venv`
2. Use absolute path to activate:
   ```bash
   source /full/path/to/drawio_mcp/venv/bin/activate
   ```
3. On Windows, enable script execution:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned
   ```

### Issue 3: Dependencies Not Installing

**Symptom**: `ModuleNotFoundError: No module named 'mcp'`

**Solution**:
1. Ensure virtual environment is activated (check for `(venv)` prefix)
2. Verify pip location:
   ```bash
   which pip  # or: where pip
   ```
3. Install again:
   ```bash
   pip install -e ".[dev]"
   ```
4. Check installed packages:
   ```bash
   pip list
   ```

### Issue 4: MCP Server Won't Start

**Symptom**: `Error: No module named 'drawio_mcp'`

**Solution**:
1. Verify working directory in IntelliJ is project root
2. Ensure package is installed:
   ```bash
   pip install -e .
   ```
3. Check `__init__.py` exists in drawio_mcp directory
4. Run from project root:
   ```bash
   cd ~/Projects/drawio_mcp
   python -m drawio_mcp.server
   ```

### Issue 5: IntelliJ Can't Find Python Interpreter

**Symptom**: `No Python interpreter configured`

**Solution**:
1. Verify venv is created: `ls venv/bin/python`
2. Manually set Python path in Preferences:
   - IntelliJ → Preferences → Python Interpreter
   - Click ⚙️ → Add
   - Browse to: `venv/bin/python` (macOS/Linux)
   - Or: `venv\Scripts\python.exe` (Windows)
3. Restart IntelliJ after changes

### Issue 6: Import Errors in IDE

**Symptom**: Red squiggly lines under imports, "unresolved reference"

**Solution**:
1. Click **File** → **Invalidate Caches**
2. Check IntelliJ uses same Python interpreter:
   - **Preferences** → **Python Interpreter**
   - Should match your venv
3. Restart IntelliJ

---

## Next Steps

### After Successful Installation

1. **Explore the Codebase**
   - Open `drawio_mcp/server.py` to understand MCP tools
   - Review `drawio_mcp/diagram_processor.py` for diagram operations
   - Check `drawio_mcp/templates.py` for available templates

2. **Create Your First Diagram**
   ```python
   from drawio_mcp.diagram_processor import DrawIOProcessor
   from drawio_mcp.templates import DiagramTemplates
   
   # Create from template
   DiagramTemplates.create_flowchart_template("my_diagram.drawio")
   
   # Load and customize
   processor = DrawIOProcessor("my_diagram.drawio")
   processor.load()
   processor.create_text_element("New Step", x=100, y=100)
   processor.save()
   ```

3. **Use Text-to-Diagram Converter**
   ```python
   from text_to_diagram import TextToDiagramConverter
   
   converter = TextToDiagramConverter()
   converter.create_diagram_from_description(
       "Start -> Process -> End",
       "my_flow.drawio"
   )
   ```

4. **Run Full Test Suite**
   ```bash
   pytest tests/ -v --cov=drawio_mcp
   ```

5. **Review Documentation**
   - Read `PROJECT_SUMMARY.md` for architecture overview
   - Check `chat.md` for implementation details
   - Run `python verify_status.py` for full system status

### Integration with AI Assistant

Once setup is complete in IntelliJ IDEA:

1. **Enable AI Features** (if available)
   - IntelliJ IDEA Ultimate → Settings → AI Assistant
   - Enable and configure

2. **Use MCP Tools via AI**
   - Ask AI assistant to create diagrams
   - Request format conversions
   - Build diagrams from descriptions

3. **Example Prompts**
   - "Create a database diagram using the ER template"
   - "Convert this description to a flowchart"
   - "Export all diagrams to SVG"

---

## Verification Checklist

After completing all steps, verify:

- ✅ Python interpreter configured in IntelliJ
- ✅ Virtual environment activated and accessible
- ✅ All dependencies installed (`pip list` shows mcp, lxml, pillow)
- ✅ Run configuration created for MCP server
- ✅ Test suite passes (`pytest tests/` shows 10 passed)
- ✅ Demo runs successfully (`python demo_usage.py` completes)
- ✅ Diagrams generate correctly (files created with proper format)
- ✅ MCP server starts without errors

---

## Quick Reference Commands

```bash
# Activate virtual environment
source venv/bin/activate          # macOS/Linux
venv\Scripts\activate.ps1         # Windows PowerShell

# Install dependencies
pip install -e ".[dev]"           # From project root

# Run tests
pytest tests/                      # All tests
pytest tests/test_manual.py        # Specific test file

# Run demo
python demo_usage.py               # 5 usage examples

# Start MCP server
python -m drawio_mcp.server        # Development mode

# Verify status
python verify_status.py            # Full system check

# Create diagram
python create_first_diagram.py     # Simple example
python create_hotel_capability_map.py  # Complex example
```

---

## Support & Resources

- **Project Documentation**: See `PROJECT_SUMMARY.md` in project root
- **Setup Details**: See `chat.md` for full implementation history
- **Code Documentation**: Docstrings in all Python files
- **MCP Specification**: https://modelcontextprotocol.io/
- **Draw.io Documentation**: https://www.drawio.com/doc/

---

## Conclusion

You now have a fully configured DrawIO MCP server in IntelliJ IDEA! 🎉

The server is ready to:
- Create professional diagrams from templates
- Convert text descriptions to diagrams
- Export in multiple formats
- Integrate with AI assistants
- Support your architecture design workflows

For questions or issues, refer to the troubleshooting section or check the project documentation.

**Happy diagramming!** 📊
