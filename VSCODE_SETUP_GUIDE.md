# DrawIO MCP Server - VS Code Setup Guide

Complete setup guide to run DrawIO MCP server in Visual Studio Code with Python support.

---

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step 1: Install Required Extensions](#step-1-install-required-extensions)
3. [Step 2: Clone Repository](#step-2-clone-repository)
4. [Step 3: Create Python Virtual Environment](#step-3-create-python-virtual-environment)
5. [Step 4: Install Dependencies](#step-4-install-dependencies)
6. [Step 5: Configure VS Code](#step-5-configure-vs-code)
7. [Step 6: Test & Verify](#step-6-test--verify)
8. [Step 7: Run MCP Server](#step-7-run-mcp-server)
9. [VS Code Extensions for AI Integration](#vs-code-extensions-for-ai-integration)
10. [Troubleshooting](#troubleshooting)

---

## Prerequisites

- **VS Code** (latest version) - Download from https://code.visualstudio.com/
- **Python** 3.10+ - Check with `python --version`
- **pip** - Usually included with Python
- **Git** - For cloning repository

---

## Step 1: Install Required Extensions

### Essential Extensions

1. **Open VS Code Extensions**
   - Press `Cmd+Shift+X` (macOS) or `Ctrl+Shift+X` (Windows/Linux)

2. **Search and Install These Extensions**

   | Extension | Publisher | Purpose |
   |-----------|-----------|---------|
   | **Python** | Microsoft | Python language support |
   | **Pylance** | Microsoft | Python type checking & intellisense |
   | **Python Debugger** | Microsoft | Debugging support |
   | **Pylint** | Microsoft | Code linting |
   | **Thunder Client** or **REST Client** | (your choice) | Testing APIs |

3. **Optional but Recommended**
   - **GitHub Copilot** - AI code assistant
   - **GitHub Copilot Chat** - Chat interface
   - **Jupyter** - Notebook support
   - **Docker** - Container management
   - **Git Graph** - Git visualization

### Installation Steps for Each

1. Click on Extension (e.g., Python)
2. Click **Install** button
3. Wait for completion (usually 10-30 seconds)
4. Reload VS Code if prompted

---

## Step 2: Clone Repository

### Option A: Using VS Code Git UI

1. **Open Command Palette**
   - Press `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows/Linux)

2. **Clone Repository**
   - Type: `Git: Clone`
   - Select the command
   - Paste: `https://github.com/your-username/drawio_mcp.git`
   - Choose location (e.g., `~/Projects`)
   - Press Enter

3. **Open Cloned Folder**
   - When prompted, click **Open**

### Option B: Using Terminal

1. **Open VS Code Terminal**
   - Press `Ctrl+`` (backtick)

2. **Clone the repository**
   ```bash
   cd ~/Projects
   git clone https://github.com/your-username/drawio_mcp.git
   cd drawio_mcp
   ```

3. **Open in VS Code**
   ```bash
   code .
   ```

---

## Step 3: Create Python Virtual Environment

### Using VS Code Command Palette

1. **Open Command Palette**
   - `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows/Linux)

2. **Create Virtual Environment**
   - Type: `Python: Create Environment`
   - Select **Venv**
   - Select Python 3.10+ interpreter
   - Wait for creation (1-2 minutes)

### Manual Creation (Terminal)

```bash
# In VS Code Terminal (Ctrl+`)
python3 -m venv venv                    # macOS/Linux
python -m venv venv                     # Windows

# Activate
source venv/bin/activate                # macOS/Linux
venv\Scripts\activate.ps1               # Windows PowerShell
venv\Scripts\activate.bat               # Windows Command Prompt
```

---

## Step 4: Install Dependencies

### Quick Install

1. **Open Terminal in VS Code** (`Ctrl+```)

2. **Ensure venv is activated**
   - Should see `(venv)` prefix in terminal

3. **Install project and dependencies**
   ```bash
   pip install -e ".[dev]"
   ```

### Verify Installation

```bash
# Check mcp installed
python -c "import mcp; print('✓ MCP installed')"

# Check lxml installed
python -c "import lxml; print('✓ lxml installed')"

# List all packages
pip list
```

---

## Step 5: Configure VS Code

### 5.1 Select Python Interpreter

1. **Click Python Version in Bottom Right**
   - You'll see something like `Python 3.10.5`

2. **Select Interpreter**
   - Click the Python version indicator
   - Choose `./venv/bin/python` (macOS/Linux)
   - Or `.\venv\Scripts\python.exe` (Windows)

3. **Verify Selection**
   - Open Terminal (`Ctrl+```)
   - Should see `(venv)` prefix automatically

### 5.2 Create Launch Configuration

1. **Create `.vscode/launch.json`**
   - Press `Cmd+Shift+D` (macOS) or `Ctrl+Shift+D` (Windows/Linux)
   - Click **Create a launch.json file**
   - Select **Python** environment

2. **Edit launch.json**
   ```json
   {
     "version": "0.2.0",
     "configurations": [
       {
         "name": "DrawIO MCP Server",
         "type": "python",
         "request": "launch",
         "module": "drawio_mcp.server",
         "console": "integratedTerminal",
         "justMyCode": false,
         "env": {
           "PYTHONUNBUFFERED": "1"
         }
       },
       {
         "name": "Run Tests",
         "type": "python",
         "request": "launch",
         "module": "pytest",
         "args": ["tests/"],
         "console": "integratedTerminal"
       }
     ]
   }
   ```

3. **Save the file**

### 5.3 Configure Settings (Optional)

1. **Open Settings**
   - Press `Cmd+,` (macOS) or `Ctrl+,` (Windows/Linux)
   - Search for "Python"

2. **Recommended Settings**
   ```json
   {
     "python.linting.enabled": true,
     "python.linting.pylintEnabled": true,
     "python.formatting.provider": "black",
     "python.testing.pytestEnabled": true,
     "python.testing.pytestArgs": ["tests"],
     "[python]": {
       "editor.defaultFormatter": "ms-python.python",
       "editor.formatOnSave": true
     }
   }
   ```

   - Or click **Open Settings (JSON)** in top right of settings

---

## Step 6: Test & Verify

### 6.1 Run Unit Tests

1. **Open Testing Panel**
   - Click Test icon in left sidebar (flask/beaker icon)
   - Or press `Cmd+Shift+T`

2. **Discover Tests**
   - Click **Discover Tests** button
   - Wait for tests to load

3. **Run All Tests**
   - Click **Run All** button (▶️)
   - Expected result: **10 passed** ✓

### 6.2 Run Demo Script

1. **Open Terminal** (`Ctrl+```)

2. **Run demo**
   ```bash
   python demo_usage.py
   ```

3. **Check output**
   ```
   ✓ Created template diagram
   ✓ Loaded diagram
   ✓ Added text element
   ✓ Exported to SVG
   ✓ Exported to DRAWIO
   ```

### 6.3 Verify Setup

1. **Run verification script**
   ```bash
   python verify_status.py
   ```

2. **Expected output**
   ```
   Status................................. 🟢 PRODUCTION READY
   Total Files............................. 6
   MCP Tools............................... 6
   Round-Trip Tests........................ 2/2
   ```

---

## Step 7: Run MCP Server

### Start the Server

1. **Select Debug Configuration**
   - Press `Cmd+Shift+D` (macOS) or `Ctrl+Shift+D` (Windows/Linux)
   - Select **DrawIO MCP Server** from dropdown

2. **Start Debugging**
   - Click **Start Debugging** button (▶️)
   - Or press `F5`

3. **Monitor Output**
   - Server output appears in Debug Console
   - You should see server startup messages

### Stop the Server

- Press `Shift+F5` or click Stop button

### Run Without Debugging

1. **Open Terminal** (`Ctrl+```)

2. **Run server**
   ```bash
   python -m drawio_mcp.server
   ```

3. **Stop with**
   - `Ctrl+C`

---

## VS Code Extensions for AI Integration

### GitHub Copilot Setup

1. **Install GitHub Copilot**
   - Open Extensions (`Cmd+Shift+X`)
   - Search "GitHub Copilot"
   - Click Install

2. **Sign in with GitHub**
   - Click "Sign in to use GitHub Copilot"
   - Authorize in browser
   - Return to VS Code

3. **Use AI Features**
   - Press `Ctrl+I` (macOS) or `Ctrl+Shift+I` for inline chat
   - Press `Cmd+Shift+I` for chat window (macOS) or `Ctrl+Shift+I` (Windows/Linux)

### Alternative AI Assistants

- **Continue.dev** - Open-source AI copilot
- **Cody by Sourcegraph** - Enterprise AI assistant
- **Cursor** - AI-first code editor

---

## Useful VS Code Keyboard Shortcuts

| Action | macOS | Windows/Linux |
|--------|-------|---------------|
| Open Terminal | `Ctrl+`` | `Ctrl+`` |
| Command Palette | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| Open File | `Cmd+P` | `Ctrl+P` |
| Find in Files | `Cmd+Shift+F` | `Ctrl+Shift+F` |
| Run Tests | `Cmd+Shift+P`, then "Python: Run Tests"  | Same |
| Debug | `F5` | `F5` |
| Stop Debug | `Shift+F5` | `Shift+F5` |
| Terminal | `Ctrl+`` | `Ctrl+`` |

---

## Workspace Settings (Recommended)

Create `.vscode/settings.json` in project root:

```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.formatting.provider": "black",
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "ms-python.python",
  "files.exclude": {
    "**/__pycache__": true,
    "**/*.pyc": true,
    "**/.pytest_cache": true
  },
  "search.exclude": {
    "**/venv": true,
    "**/.git": true
  }
}
```

---

## Troubleshooting

### Issue 1: Python Interpreter Not Found

**Symptom**: "Python not found" when running code

**Solution**:
1. Click Python version indicator (bottom right)
2. Select interpreter from dropdown
3. Make sure to select `./venv/bin/python`

### Issue 2: Module Not Found Error

**Symptom**: `ModuleNotFoundError: No module named 'mcp'`

**Solution**:
1. Check venv is activated: `(venv)` should show in terminal
2. Reinstall: `pip install -e ".[dev]"`
3. Reload VS Code: `Cmd+Shift+P` → **Reload Window**

### Issue 3: Tests Not Discovered

**Symptom**: Test explorer shows no tests

**Solution**:
1. Open Command Palette: `Cmd+Shift+P`
2. Type: **Python: Configure Tests**
3. Select **pytest**
4. Click **Discover Tests** in Test panel

### Issue 4: Terminal Not Using venv

**Symptom**: Terminal shows `$` instead of `(venv) $`

**Solution**:
1. Close terminal: Click X
2. Open new terminal: `Ctrl+``
3. Should auto-activate venv
4. If not: Run `source venv/bin/activate` (macOS/Linux)

### Issue 5: Slow IntelliSense

**Symptom**: Red squiggles and slow autocomplete

**Solution**:
1. Disable Pylint: `Cmd+,` → Search "Pylint" → Uncheck
2. Use Pylance only (installed by default)
3. Restart VS Code: `Cmd+Shift+P` → **Reload Window**

---

## Quick Commands

```bash
# Create venv
python3 -m venv venv

# Activate venv
source venv/bin/activate              # macOS/Linux
venv\Scripts\activate.ps1             # Windows

# Install dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/

# Start MCP server
python -m drawio_mcp.server

# Run demo
python demo_usage.py

# Check status
python verify_status.py
```

---

## VS Code File Tree

Expected project structure:

```
drawio_mcp/
├── .vscode/
│   ├── launch.json          # Debug configurations
│   └── settings.json        # Workspace settings
├── drawio_mcp/
│   ├── __init__.py
│   ├── server.py            # MCP server
│   ├── diagram_processor.py # Core engine
│   └── templates.py         # Templates
├── tests/
│   ├── test_manual.py       # Test suite
│   └── diagrams/            # Test fixtures
├── venv/                    # Virtual environment
├── pyproject.toml           # Project config
├── README.md
└── INTELLIJ_SETUP_GUIDE.md
```

---

## Next Steps

1. **Explore Code**
   - Open `drawio_mcp/server.py`
   - Review MCP tools and resources

2. **Create First Diagram**
   - Run `create_first_diagram.py`
   - Open generated `.drawio` file in Draw.io

3. **View Examples**
   - Check `tests/diagrams/` for sample diagrams
   - Run `demo_usage.py` for code examples

4. **Customize**
   - Edit templates in `drawio_mcp/templates.py`
   - Create custom diagram generators
   - Add to your workflow

---

## Conclusion

You now have DrawIO MCP fully configured in VS Code! 🎉

Start creating diagrams with:
```bash
python create_first_diagram.py
# or
python create_hotel_capability_map.py
```

Happy coding! 📊
