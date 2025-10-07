# AI Chatbot with Python FastAPI

A complete, beginner-friendly AI-powered chatbot application built with FastAPI. Features a REST API backend with support for multiple AI providers (OpenAI, Anthropic Claude, Google Gemini) and a responsive Bootstrap-based chat interface.

## Features

- **Multi-Provider Support**: Easily switch between OpenAI, Anthropic Claude, and Google Gemini
- **REST API**: Clean, documented API endpoints for chat interactions
- **Web-Based Chat UI**: Modern, responsive interface with auto-scroll and typing indicators
- **Session Management**: In-memory chat history per session
- **Error Handling**: Comprehensive error handling for API failures and validation
- **Auto-Generated Docs**: Swagger UI documentation at `/docs`
- **Beginner-Friendly**: Well-commented, modular code structure

## Project Structure

```
chatbot_app/
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── models.py        # Pydantic schemas
│   ├── services.py      # AI provider integration
│   ├── routes.py        # API routes
│   └── templates/
│       └── index.html   # Chat UI
├── tests/
│   └── test_routes.py   # API tests
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
└── README.md           # This file
```

## Setup Instructions

### Prerequisites

Before you begin, ensure you have the following installed on your local machine:

- **Python 3.11 or higher**: [Download Python](https://www.python.org/downloads/)
  - Check your version: `python --version` or `python3 --version`
- **pip**: Python package installer (comes with Python)
  - Check your version: `pip --version` or `pip3 --version`
- **Git** (optional, for cloning): [Download Git](https://git-scm.com/downloads)
- **An API key** from at least one AI provider:
  - [OpenAI API Key](https://platform.openai.com/api-keys) - Sign up and create an API key
  - [Anthropic API Key](https://console.anthropic.com/) - Sign up for Claude access
  - [Google Gemini API Key](https://makersuite.google.com/app/apikey) - Get your Gemini API key

### Local Installation (Detailed Steps)

#### Step 1: Download or Clone the Project

**Option A: Clone with Git**
```bash
git clone <repository-url>
cd chatbot_app
```

**Option B: Download ZIP**
1. Download the project as a ZIP file
2. Extract it to your desired location
3. Open terminal/command prompt and navigate to the project folder:
   ```bash
   cd path/to/chatbot_app
   ```

#### Step 2: Create a Virtual Environment (Recommended)

Using a virtual environment keeps your project dependencies isolated.

**On macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate
```

**On Windows (Command Prompt):**
```cmd
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate.bat
```

**On Windows (PowerShell):**
```powershell
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\Activate.ps1
```

You should see `(venv)` in your terminal prompt when activated.

#### Step 3: Install Dependencies

With your virtual environment activated, install all required packages:

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI (web framework)
- Uvicorn (ASGI server)
- OpenAI, Anthropic, and Google Generative AI SDKs
- Other required dependencies

**Verify installation:**
```bash
pip list
```

#### Step 4: Set Up Environment Variables

1. **Copy the example file:**
   
   **On macOS/Linux:**
   ```bash
   cp .env.example .env
   ```
   
   **On Windows:**
   ```cmd
   copy .env.example .env
   ```

2. **Edit the `.env` file** with your preferred text editor:
   
   ```bash
   # On macOS/Linux
   nano .env
   # or
   vim .env
   # or use any text editor
   
   # On Windows
   notepad .env
   ```

3. **Configure your AI provider:**
   
   Choose ONE provider and add its API key:
   
   ```env
   # Example for OpenAI
   AI_PROVIDER=openai
   AI_MODEL=gpt-4o-mini
   OPENAI_API_KEY=sk-proj-your-actual-key-here
   
   # Leave other keys empty if not using them
   ANTHROPIC_API_KEY=
   GEMINI_API_KEY=
   ```

4. **Save the file** and close your editor

#### Step 5: Run the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 5000
```

**Command breakdown:**
- `app.main:app` - Points to the FastAPI app in `app/main.py`
- `--reload` - Auto-restart on code changes (development mode)
- `--host 0.0.0.0` - Makes server accessible on all network interfaces
- `--port 5000` - Runs on port 5000

You should see output like:
```
INFO:     Uvicorn running on http://0.0.0.0:5000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

#### Step 6: Access the Application

Open your web browser and navigate to:

- **Chat Interface**: http://localhost:5000
- **API Documentation**: http://localhost:5000/docs
- **Health Check**: http://localhost:5000/health

### Quick Start Summary

```bash
# 1. Navigate to project
cd chatbot_app

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your API key

# 5. Run the application
uvicorn app.main:app --reload --host 0.0.0.0 --port 5000

# 6. Open browser to http://localhost:5000
```

### Running on Replit

1. **Import this project to Replit**

2. **Set up Secrets** (in Replit's Secrets tab):
   - Add `AI_PROVIDER` (e.g., `openai`)
   - Add the corresponding API key (e.g., `OPENAI_API_KEY`)
   - Optionally add `AI_MODEL` to specify a custom model

3. **Click the Run button** - Replit will automatically:
   - Install dependencies
   - Start the FastAPI server
   - Open the chat interface

## Configuration

### Choosing an AI Provider

Edit your `.env` file:

**For OpenAI (GPT)**:
```env
AI_PROVIDER=openai
AI_MODEL=gpt-4o-mini
OPENAI_API_KEY=sk-...
```

**For Anthropic Claude**:
```env
AI_PROVIDER=claude
AI_MODEL=claude-3-5-sonnet-20241022
ANTHROPIC_API_KEY=sk-ant-...
```

**For Google Gemini**:
```env
AI_PROVIDER=gemini
AI_MODEL=gemini-1.5-flash
GEMINI_API_KEY=...
```

### Available Models

**OpenAI**:
- `gpt-4o` (most capable)
- `gpt-4o-mini` (fast and affordable)
- `gpt-4-turbo`
- `gpt-3.5-turbo`

**Anthropic Claude**:
- `claude-3-5-sonnet-20241022` (balanced)
- `claude-3-opus-20240229` (most capable)
- `claude-3-haiku-20240307` (fastest)

**Google Gemini**:
- `gemini-1.5-pro` (most capable)
- `gemini-1.5-flash` (fast and efficient)
- `gemini-pro`

## API Endpoints

### POST /api/chat
Send a message and get an AI response.

**Request**:
```json
{
  "message": "Hello, how are you?",
  "session_id": "optional_session_id"
}
```

**Response**:
```json
{
  "response": "I'm doing well, thank you! How can I help you today?",
  "session_id": "optional_session_id",
  "message_count": 2
}
```

### GET /api/history/{session_id}
Retrieve chat history for a session.

### DELETE /api/history/{session_id}
Clear chat history for a session.

### GET /health
Health check endpoint.

## Running Tests

Run the test suite:
```bash
pytest tests/test_routes.py -v
```

Run tests with coverage:
```bash
pytest tests/test_routes.py -v --cov=app
```

## Usage Examples

### Using the Web UI

1. Open http://localhost:5000 in your browser
2. Type your message in the input box
3. Press Enter or click "Send"
4. The AI response will appear in the chat window

### Using the API with curl

```bash
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is FastAPI?", "session_id": "my_session"}'
```

### Using the API with Python

```python
import requests

response = requests.post(
    "http://localhost:5000/api/chat",
    json={
        "message": "Tell me a joke",
        "session_id": "python_session"
    }
)

print(response.json()["response"])
```

## Troubleshooting

### Common Setup Issues

#### Python Version Issues

**Problem**: `python: command not found` or wrong version
```bash
# Solution: Check if Python is installed
python --version
python3 --version

# If not installed, download from python.org
# On macOS with Homebrew:
brew install python@3.11

# On Ubuntu/Debian:
sudo apt update
sudo apt install python3.11
```

#### Virtual Environment Issues

**Problem**: Cannot activate virtual environment on Windows PowerShell
```powershell
# Solution: Enable script execution
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate again
venv\Scripts\Activate.ps1
```

**Problem**: `venv` command not working
```bash
# Solution: Use the full module path
python3 -m venv venv
```

#### Dependency Installation Issues

**Problem**: `pip install` fails with permission errors
```bash
# Solution 1: Use virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# Solution 2: Install for current user only
pip install --user -r requirements.txt
```

**Problem**: Package installation is slow or times out
```bash
# Solution: Use a different mirror
pip install -r requirements.txt --index-url https://pypi.org/simple
```

### Runtime Issues

#### API Key Errors

**Error**: `ValueError: OPENAI_API_KEY not found in environment variables`

**Solutions**:
1. Verify your `.env` file exists in the project root directory
2. Check that the `.env` file contains the API key:
   ```bash
   cat .env  # On macOS/Linux
   type .env  # On Windows
   ```
3. Ensure there are no spaces around the `=` sign:
   ```env
   # Correct:
   OPENAI_API_KEY=sk-proj-...
   
   # Wrong:
   OPENAI_API_KEY = sk-proj-...
   ```
4. Restart the server after modifying `.env`

**Error**: `401 Unauthorized` from AI provider

**Solutions**:
- Verify your API key is valid and active
- Check if you have credits/quota remaining on your account
- For OpenAI: Visit https://platform.openai.com/account/api-keys
- For Anthropic: Visit https://console.anthropic.com/
- For Gemini: Visit https://makersuite.google.com/app/apikey

#### Provider Configuration Errors

**Error**: `Unsupported AI provider: <name>`

**Solutions**:
- Check `AI_PROVIDER` in `.env` is exactly: `openai`, `claude`, or `gemini`
- No capital letters, no extra spaces
- Valid values:
  ```env
  AI_PROVIDER=openai     # ✓
  AI_PROVIDER=claude     # ✓
  AI_PROVIDER=anthropic  # ✓
  AI_PROVIDER=gemini     # ✓
  AI_PROVIDER=google     # ✓
  
  AI_PROVIDER=OpenAI     # ✗ (wrong case)
  AI_PROVIDER=gpt        # ✗ (invalid)
  ```

#### Port Issues

**Error**: `[Errno 48] Address already in use` or `[WinError 10048]`

**Solutions**:
1. Use a different port:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 5001
   ```

2. Find and kill the process using port 5000:
   ```bash
   # On macOS/Linux:
   lsof -ti:5000 | xargs kill -9
   
   # On Windows (PowerShell):
   Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess | Stop-Process
   
   # On Windows (Command Prompt):
   netstat -ano | findstr :5000
   taskkill /PID <PID> /F
   ```

#### Module Import Errors

**Error**: `ModuleNotFoundError: No module named 'fastapi'` (or other modules)

**Solutions**:
1. Ensure virtual environment is activated:
   ```bash
   # Check if you see (venv) in your prompt
   # If not, activate it:
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows
   ```

2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Verify installation:
   ```bash
   pip list | grep fastapi  # Should show fastapi version
   ```

#### Browser/UI Issues

**Error**: "Failed to load resource: the server responded with a status of 500"

**Solutions**:
1. Check server logs in terminal for detailed error messages
2. Verify your API key is set correctly
3. Test the API directly:
   ```bash
   curl http://localhost:5000/health
   ```

**Error**: Chat interface loads but messages don't send

**Solutions**:
1. Open browser console (F12) and check for errors
2. Verify the API endpoint is working:
   ```bash
   curl -X POST http://localhost:5000/api/chat \
     -H "Content-Type: application/json" \
     -d '{"message": "test"}'
   ```
3. Check if your API provider's API key is valid and has quota

#### Environment Variable Not Loading

**Problem**: `.env` file exists but variables aren't being read

**Solutions**:
1. Make sure `.env` is in the project root (same directory as `app/` folder)
2. Check file name is exactly `.env` (not `env.txt` or `.env.txt`)
3. Restart the server after changing `.env`
4. Manually verify the file can be read:
   ```bash
   # On macOS/Linux:
   cat .env
   
   # On Windows:
   type .env
   ```

### Getting Help

If you're still having issues:

1. **Check server logs**: The terminal where uvicorn is running shows detailed error messages
2. **Test the API directly**: Use the Swagger UI at http://localhost:5000/docs to test endpoints
3. **Verify installation**: Run `pip list` to see all installed packages
4. **Check Python version**: Ensure you're using Python 3.11 or higher with `python --version`

### Fresh Start

If nothing works, try a complete fresh start:

```bash
# 1. Deactivate current environment (if active)
deactivate

# 2. Remove virtual environment
rm -rf venv  # On macOS/Linux
rmdir /s venv  # On Windows

# 3. Create new virtual environment
python3 -m venv venv

# 4. Activate it
source venv/bin/activate  # On macOS/Linux
venv\Scripts\activate  # On Windows

# 5. Upgrade pip
pip install --upgrade pip

# 6. Install dependencies fresh
pip install -r requirements.txt

# 7. Verify .env exists and is configured
cat .env  # or: type .env on Windows

# 8. Run the application
uvicorn app.main:app --reload --host 0.0.0.0 --port 5000
```

## Contributing

Feel free to submit issues or pull requests to improve this chatbot!

## License

MIT License - feel free to use this project for learning and development.
