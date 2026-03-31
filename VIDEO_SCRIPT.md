# DrawIO MCP Setup - Video Script

**Duration**: 15-20 minutes  
**Level**: Beginner to Intermediate  
**Target**: Python developers setting up DrawIO MCP server

---

## 📹 Video Script: Complete DrawIO MCP Setup

### INTRO (0:00 - 0:30)

**[INTRO VISUALS: Drawing board animations, coding, diagrams]**

**VOICEOVER:**
"Hey everyone! In this tutorial, I'm going to show you how to set up the DrawIO MCP server - a powerful tool that lets you create professional diagrams programmatically. Whether you're using IntelliJ IDEA or VS Code, I'll walk you through every single step.

By the end of this video, you'll have a fully functional diagram generation system integrated with your IDE. Let's get started!"

**[TEXT ON SCREEN: "DrawIO MCP Setup - Complete Guide"]**

---

### SECTION 1: Prerequisites Check (0:30 - 2:00)

**[SCREEN: Terminal window]**

**VOICEOVER:**
"First, let's make sure you have everything installed. You'll need:
1. Python version 3.10 or higher
2. pip - the Python package manager
3. Git for cloning the repository
4. Your IDE - either IntelliJ IDEA or VS Code

Let me quickly verify I have these on my system."

**[DEMO: Open terminal, run commands]**

```bash
python --version
# ➜ Python 3.13.12

pip --version
# ➜ pip 24.0.3

git --version
# ➜ git version 2.39.3
```

**VOICEOVER:**
"Great! Everything looks good. If you don't have Python installed, head over to python.org - the link is in the description."

**[TEXT ON SCREEN: "https://www.python.org/"]**

---

### SECTION 2: Clone the Repository (2:00 - 3:30)

**[SCREEN: File explorer and terminal]**

**VOICEOVER:**
"Next, we need to get the DrawIO MCP code. I'm going to clone the repository from GitHub."

**[DEMO: Open terminal, navigate to projects folder]**

```bash
cd ~/Projects
git clone https://github.com/your-username/drawio_mcp.git
cd drawio_mcp
```

**[SCREEN: Show directory structure]**

```
drawio_mcp/
├── drawio_mcp/         # Main package
├── tests/              # Test files
├── pyproject.toml      # Configuration
└── README.md           # Documentation
```

**VOICEOVER:**
"Now we have all the source code. Notice the main package is in the drawio_mcp folder, and we have tests and configuration files."

---

### SECTION 3: Create Virtual Environment (3:30 - 5:00)

**[SCREEN: Terminal with clear prompt]**

**VOICEOVER:**
"Python best practice dictates we use a virtual environment to keep dependencies isolated. Let's create one."

**[DEMO: Run commands]**

```bash
python3 -m venv venv
```

**VOICEOVER:**
"This creates a new virtual environment in a folder called 'venv'. Now we need to activate it."

**[DEMO: Activate venv]**

```bash
source venv/bin/activate
# Now you should see (venv) at the start of your prompt
```

**VOICEOVER:**
"Perfect! Notice the '(venv)' prefix in my prompt. This means the virtual environment is active."

**[TEXT ON SCREEN: "Windows users: venv\Scripts\activate.ps1"]**

---

### SECTION 4: Install Dependencies (5:00 - 6:30)

**[SCREEN: Terminal showing pip install]**

**VOICEOVER:**
"Now we install all the required packages. This includes the MCP framework, XML processing with lxml, image handling with Pillow, and testing tools."

**[DEMO: Run install command]**

```bash
pip install -e ".[dev]"
```

**VOICEOVER:**
"The -e flag means 'editable install' - this is perfect for development. And the [dev] installs both core and development dependencies."

**[SCREEN: Show progress of installation - wait a moment]**

**VOICEOVER:**
"While that's installing, let me tell you what we're getting:
- MCP: The Model Context Protocol framework
- lxml: For XML processing
- Pillow: For image handling
- pytest: For testing
- black and ruff: For code formatting and linting"

**[SCREEN: Installation complete, show success]**

**VOICEOVER:**
"And... done! All dependencies are installed."

---

### SECTION 5: Verify Installation (6:30 - 7:30)

**[SCREEN: Terminal with Python import tests]**

**VOICEOVER:**
"Let's quickly verify everything installed correctly."

**[DEMO: Run verification]**

```bash
python -c "import mcp; print('✓ MCP installed')"
python -c "import lxml; print('✓ lxml installed')"
pytest tests/
```

**[SCREEN: Show test output - 10 passed]**

**VOICEOVER:**
"Excellent! All 10 tests pass. This means the core functionality is working perfectly."

---

### SECTION 6: IntelliJ IDEA Setup (7:30 - 12:00)

**[SCREEN: Desktop, then IntelliJ IDEA launch]**

**VOICEOVER:**
"Now let's configure IntelliJ IDEA. If you're using VS Code, stick around - I have a separate section for that coming up."

**[DEMO: Launch IntelliJ]**

**VOICEOVER:**
"Step 1: Open the project in IntelliJ. I'll click File → Open."

**[SCREEN: File menu, Open dialog]**

**VOICEOVER:**
"I'll navigate to the drawio_mcp folder and click Open."

**[DEMO: Navigate and select folder]**

**VOICEOVER:**
"IntelliJ is loading the project. This might take a moment on first load."

**[SCREEN: Project loading,then welcome screen]**

**VOICEOVER:**
"Step 2: Configure the Python interpreter. I need to tell IntelliJ where my Python is."

**[DEMO: Open Preferences]**

**SCREEN: Preferences window**

**VOICEOVER:**
"I'll open IntelliJ Preferences - on Mac that's under IntelliJ IDEA menu, or on Windows/Linux it's under File → Settings."

**[SCREEN: Show navigation to Python Interpreter]**

**VOICEOVER:**
"Now I navigate to Project → Python Interpreter."

**[DEMO: Click Preferences, navigate path]**

**VOICEOVER:**
"I see the Python interpreters option. I'll click the gear icon to add my virtual environment."

**[SCREEN: Interpreter selection, gear icon, dropdown]**

**DEMO: Click Add, select Existing Interpreter**

**VOICEOVER:**
"I'll choose 'Existing Environment' and browse to my venv."

**[SCREEN: File browser, navigate to venv/bin/python]**

**VOICEOVER:**
"Here's my virtual environment Python executable. I'll select it and click OK."

**[DEMO: Select, confirm]**

**SCREEN: Back to Preferences, interpreter is now set**

**VOICEOVER:**
"Perfect! Now IntelliJ knows to use my virtual environment. I can click OK to close preferences."

**[DEMO: Click OK]**

**VOICEOVER:**
"Step 3: Let's create a Run Configuration for our MCP server."

**[SCREEN: Run menu open]**

**DEMO: Click Run → Edit Configurations**

**SCREEN: Run Configurations dialog**

**VOICEOVER:**
"I'll click the plus sign to add a new configuration, then select Python."

**[DEMO: + button, select Python]**

**VOICEOVER:**
"Now I'll configure it:
- Name: DrawIO MCP Server
- Script path: drawio_mcp/server.py
- Working directory: the project root
- And make sure the interpreter is my venv"

**[SCREEN: Fill in each field as narrated]**

**DEMO: Type in fields, select interpreter**

**VOICEOVER:**
"And I'll add an environment variable: PYTHONUNBUFFERED=1. This makes output display in real-time."

**[SCREEN: Add env variable]**

**VOICEOVER:**
"Now I can click OK to save this configuration."

**[DEMO: Click OK]**

**SCREEN: Back to IntelliJ main window**

**VOICEOVER:**
"Step 4: Let's test that everything works. I'll open the terminal and run our tests."

**[SCREEN: Terminal tab opens at bottom]**

**[DEMO: Click View → Tool Windows → Terminal]**

**VOICEOVER:**
"Perfect! I have the terminal open. Let me run the test suite."

```bash
pytest tests/
```

**[SCREEN: Tests running, showing progress]**

**VOICEOVER:**
"And... all 10 tests pass! Our setup is working correctly."

**[SCREEN: Test results showing 10 passed]**

---

### SECTION 7: VS Code Setup (12:00 - 14:30)

**[SCREEN: Switch to VS Code]**

**VOICEOVER:**
"Now let's do the same setup in VS Code, which is a lighter-weight option."

**[DEMO: Open VS Code]**

**VOICEOVER:**
"Step 1: Install the Python extension. I'll click on the Extensions icon."

**[SCREEN: Extensions panel opens]**

**VOICEOVER:**
"I'll search for 'Python' and install the official Microsoft extension."

**[DEMO: Search, click Install]**

**SCREEN: Extension installing]**

**VOICEOVER:**
"While that installs, I should also install Pylance for better code intelligence."

**[DEMO: Search Pylance, install]**

**VOICEOVER:**
"Step 2: Open the DrawIO MCP folder. File → Open Folder."

**[SCREEN: File menu, Open Folder]**

**DEMO: Navigate to drawio_mcp folder, select**

**VOICEOVER:**
"Step 3: Create the virtual environment in VS Code. I'll use the Command Palette - Cmd+Shift+P on Mac, Ctrl+Shift+P on Windows/Linux."

**[SCREEN: Command Palette opens]**

**VOICEOVER:**
"I'll type 'Python: Create Environment'"

**[DEMO: Type, select from dropdown]**

**VOICEOVER:**
"I'll select 'Venv' and then choose my Python interpreter."

**[SCREEN: Options dropdown]**

**DEMO: Select Venv, choose Python 3.10+**

**VOICEOVER:**
"VS Code will create the virtual environment automatically. This might take a minute."

**[SCREEN: Progress bar, venv creation]**

**VOICEOVER:**
"Great! The venv is created. Now I'll open the terminal to install dependencies."

**[DEMO: Terminal icon, click or Ctrl+backtick]**

**SCREEN: Terminal opens at bottom**

**VOICEOVER:**
"Notice that VS Code automatically activated the venv - I can see (venv) in the terminal prompt."

**[SCREEN: Terminal showing (venv) prefix]**

**VOICEOVER:**
"Now I'll install the dependencies."

```bash
pip install -e ".[dev]"
```

**[DEMO: Type command, let it run]**

**VOICEOVER:**
"While that's installing, let me create a launch configuration for running the server."

**[SCREEN: Switch to file explorer, create .vscode folder]**

**DEMO: Right-click, create folder named .vscode**

**VOICEOVER:**
"I'll create a launch.json file for our debug configuration."

**[DEMO: Create file launch.json inside .vscode]**

**VOICEOVER:**
"Here's the configuration we need."

**[SCREEN: Show JSON content being pasted/typed]**

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "DrawIO MCP Server",
      "type": "python",
      "request": "launch",
      "module": "drawio_mcp.server",
      "console": "integratedTerminal"
    }
  ]
}
```

**VOICEOVER:**
"Now when I press F5, it will start the DrawIO MCP server. Let me test that the installation is complete."

**[SCREEN: Terminal, installation complete]**

**VOICEOVER:**
"All dependencies are installed! Let me run the test suite to verify everything works."

```bash
pytest tests/
```

**[DEMO: Run tests]**

**SCREEN: Tests passing**

**VOICEOVER:**
"Perfect! All tests pass. We're ready to start creating diagrams."

---

### SECTION 8: Create Your First Diagram (14:30 - 17:00)

**[SCREEN: Back in either IDE, terminal open]**

**VOICEOVER:**
"Let's create our first diagram to make sure everything is working. I'll run a script that generates a sample flowchart."

**[DEMO: Run command]**

```bash
python create_first_diagram.py
```

**[SCREEN: Script runs, creates file]**

**VOICEOVER:**
"The script created three files: an XML file, an SVG for web viewing, and a .drawio file for editing in Draw.io."

**[SCREEN: File explorer shows created files]**

**VOICEOVER:**
"Let's open the .drawio file in Draw.io to see our diagram."

**[DEMO: Open browser, go to draw.io]**

**SCREEN: draw.io website**

**VOICEOVER:**
"I'll click File → Open and select my diagram file."

**[DEMO: File → Open, select .drawio file]**

**SCREEN: Diagram loads in Draw.io**

**VOICEOVER:**
"And here's our diagram! It loaded perfectly. This is a simple flowchart, but you can create much more complex diagrams programmatically."

**[SCREEN: Show diagram, zoom in, show different elements]**

**VOICEOVER:**
"Let me show you a more complex example - the hotel capability map we created."

**[DEMO: Open hotel_capability_map.drawio]**

**SCREEN: Complex diagram loads, showing domains, capabilities, value streams**

**VOICEOVER:**
"This is a professional ArchiMate-style business architecture diagram with 4 domains, 12 capabilities, 3 value streams, and a strategic priority legend. All created programmatically!"

---

### SECTION 9: Next Steps (17:00 - 18:30)

**[SCREEN: IDE window with code]**

**VOICEOVER:**
"Now that you have everything set up, here are your next steps:

First, explore the codebase. You have:
- DrawIOProcessor: the core engine for manipulating diagrams
- DiagramTemplates: pre-built templates you can customize
- TextToDiagramConverter: converts natural language to diagrams
- server.py: the MCP server with 6 tools and 3 resources"

**[DEMO: Show each file briefly]**

**VOICEOVER:**
"Second, customize the templates to match your use case. Open templates.py and modify the domain colors, capability names, or add new templates."

**[SCREEN: Open templates.py]**

**VOICEOVER:**
"Third, integrate with your AI assistant. If you have GitHub Copilot or another AI tool, it can now use the MCP server to create diagrams based on natural language descriptions on command."

**[SCREEN: Show example - Copilot chat interface]**

**VOICEOVER:**
"And fourth, check out the included documentation. We have:
- PROJECT_SUMMARY.md: Complete architecture overview
- QUICK_START.md: Fast reference
- demo_usage.py: Code examples"

**[SCREEN: Show files in explorer]**

---

### OUTRO (18:30 - 20:00)

**[SCREEN: Return to main title slide]**

**VOICEOVER:**
"You now have a complete DrawIO MCP setup in either IntelliJ IDEA or VS Code. You can:
- Create professional diagrams from templates
- Generate diagrams from text descriptions
- Export to multiple formats
- Integrate with AI assistants
- Customize everything for your needs"

**[TEXT ON SCREEN: Show bullet points]**

**VOICEOVER:**
"If you found this helpful, please like and subscribe for more developer tools and tutorials. Leave a comment below if you have questions or run into issues.

Links to all documentation and source code are in the description."

**[TEXT ON SCREEN: "Links in Description"]**

**VOICEOVER:**
"Thanks for watching, and happy diagramming!"

**[SCREEN: Fade to black with end screen showing subscribe button]**

---

## 📝 Video Description Template

```
DrawIO MCP Server - Complete Setup Guide

Learn how to set up the DrawIO MCP (Model Context Protocol) server 
in IntelliJ IDEA and VS Code. This tutorial covers:

✓ Prerequisites & environment setup
✓ Creating Python virtual environments
✓ Installing dependencies
✓ Configuring IntelliJ IDEA
✓ Configuring VS Code
✓ Running tests and verification
✓ Creating your first diagram
✓ Working with complex diagrams
✓ Next steps and customization

Timestamps:
0:00 Intro
0:30 Prerequisites Check
2:00 Clone Repository
3:30 Create Virtual Environment
5:00 Install Dependencies
6:30 Verify Installation
7:30 IntelliJ IDEA Setup
12:00 VS Code Setup
14:30 Create First Diagram
17:00 Next Steps
18:30 Outro

Resources:
- GitHub: https://github.com/your-username/drawio_mcp
- Draw.io: https://draw.io
- MCP Documentation: https://modelcontextprotocol.io/

Like, subscribe, and leave a comment!
```

---

## 🎬 Production Notes

### Camera/Screen Recording Setup
- Record at 1920x1080 resolution
- Use VS Code or IDE with clear font (size 16+)
- Ensure terminal text is readable
- Use good lighting for intro/outro

### Audio
- Use clear, friendly narration tone
- Speak at moderate pace (not too fast)
- Add background music at low volume during setup sections
- Use sound effects for positive confirmations (ding for success)

### Editing Tips
- Pause at key moments (tests passing, diagram opening)
- Speed up boring sections (dependency installation)
- Add text callouts for important commands
- Use cursor highlighting for mouse actions
- Insert code snippets as overlays

### Thumbnails
- Bold text: "DrawIO MCP Setup"
- Background: Code editor or diagram screenshot
- Add checkmarks or success indicators
- Include both IDE logos (IntelliJ + VS Code)

---

## 💡 Alternative Versions

### Short Version (5 minutes)
- Skip detailed theory
- Quick-start focus
- Jump to results
- Target: experienced developers

### Live Stream Version (30 minutes+)
- Include Q&A sections
- Live debugging scenarios
- Audience interaction
- Extra: troubleshooting tips

### Tutorial Series (3-4 videos)
1. Setup & Prerequisites (10 min)
2. IntelliJ IDEA Configuration (10 min)
3. VS Code Configuration (10 min)
4. Advanced: Custom Diagrams (15 min)

