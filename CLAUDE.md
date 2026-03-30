# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a **LangChain + Streamlit chatbot application** that provides both a web-based interface and a console-based chat interface. The application integrates with Ollama to run local language models.

**Current LLM Model:** `llama3.1:8b` (configured in both `app.py:122` and `main.py:7`)

## Quick Start

### Run the Streamlit Web App
```bash
streamlit run app.py
```
The app will be available at `http://localhost:8501`

### Run the Console Version
```bash
python main.py
```

### Install Dependencies
The project uses **UV** for package management (see `uv.lock`):
```bash
uv sync
```
Or install manually:
```bash
pip install -e .
```

## Architecture

### Core Components

**`app.py`** - Streamlit Web Application
- Professional web UI with gradient header, sidebar controls, and styled chat interface
- Session state management for chat history
- Cached LLM initialization (`@st.cache_resource`)
- Real-time conversation statistics in sidebar
- Features: message bubbles, typing indicators, error handling

**`main.py`** - Console-Based Chat
- Simple CLI interface with input loop
- Same LangChain functionality as web version
- Commands: `quit` (exit), `clear` (reset history)

### LangChain Integration

Both files use the same LangChain setup:
```python
ChatOllama(model="llama3.1:8b", temperature=0.7)
ChatPromptTemplate with system message + MessagesPlaceholder
StrOutputParser for response parsing
```

**Configuration:**
- **Model:** `llama3.1:8b` (Ollama model)
- **Temperature:** `0.7`
- **Max Turns:** `10` conversation turns (20 messages total)

### Dependencies (pyproject.toml)

```toml
langchain>=1.2.10
langchain-ollama>=1.0.1
ollama>=0.6.1
streamlit>=1.55.0
```

## Key Features

1. **Conversation Management:**
   - Maintains chat history in session state
   - 10-turn limit with warning when approaching limit
   - Clear history functionality

2. **Error Handling:**
   - Graceful error messages for API failures
   - Context window full warnings
   - Connection error handling

3. **Professional UI (app.py):**
   - Blue gradient theme (#1e3a8a → #3b82f6)
   - User messages: blue bubbles (#eff6ff)
   - Assistant messages: green bubbles (#f0fdf4)
   - Sidebar with statistics and controls
   - Custom CSS styling

## Development Notes

- **Ollama must be running** before starting the application
- **Model must be pulled:** `ollama pull llama3.1:8b`
- Session state persists across Streamlit reruns
- `@st.cache_resource` ensures LLM initialization happens only once
- All LangChain message types used: `SystemMessage`, `HumanMessage`, `AIMessage`

## Configuration Files

- **`pyproject.toml`** - Project dependencies and metadata
- **`uv.lock`** - UV lock file for reproducible builds
- **`.env.example`** - Example environment variables template
- **`src/`** - Placeholder module structure (currently empty)

## File Structure

```
C:\Users\HP\Desktop\langchain_streamlit\
├── app.py              # Streamlit web application (main entry point)
├── main.py             # Console-based chat interface
├── pyproject.toml      # Dependencies and project config
├── uv.lock            # UV lock file
├── .env.example       # Environment variables template
├── .gitignore
├── .python-version
└── src/               # Placeholder architecture (mostly empty)
    ├── __init__.py
    ├── config/        # Empty (settings.py: 0 lines)
    ├── core/          # Empty (logging.py: 0 lines)
    ├── providers/     # Empty (ollama.py, openai.py: 0 lines each)
    ├── api/           # Empty
    ├── models/        # Empty
    └── services/      # Empty
```

## Common Development Tasks

### Modify the LLM Model
Edit both files:
- `app.py:122` - Change `model="llama3.1:8b"`
- `main.py:7` - Change `model="llama3.1:8b"`

### Adjust Conversation Limit
Modify `MAX_TURNS` variable in both files (currently `10`)

### Update Dependencies
Edit `pyproject.toml`, then run:
```bash
uv sync
```

### Add New Features
- **Web UI:** Modify `app.py` (custom CSS in `st.markdown()` blocks)
- **Console UI:** Modify `main.py` (simple input loop)

## Requirements

- **Python:** >=3.11.14
- **Ollama:** Must be installed and running locally
- **Model:** Pull required model with `ollama pull llama3.1:8b`

## Important Implementation Details

1. **Message History Management:**
   ```python
   chat_history.append(HumanMessage(content=question))
   chat_history.append(AIMessage(content=response))
   ```
   Each turn adds 2 messages to the history

2. **Turn Calculation:**
   ```python
   current_turns = len(chat_history) // 2
   ```

3. **Cache Decorators:**
   ```python
   @st.cache_resource
   def initialize_llm():
   ```
   Prevents re-initialization on Streamlit reruns

4. **System Prompt:**
   ```
   "You are helpful AI Assistant"
   ```
   Fixed system message in prompt template