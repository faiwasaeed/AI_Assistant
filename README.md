# AI Assistant Chatbot

A modern, full-featured chatbot application built with **LangChain**, **Streamlit**, and **Ollama**. Features both a beautiful web interface and a simple console interface for interacting with local language models.

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.55+-red.svg)
![LangChain](https://img.shields.io/badge/LangChain-1.2.10+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### Web Interface (`app.py`)
- 🎨 **Professional UI** with gradient theme and modern design
- 📊 **Real-time Statistics** - Track conversation turns in sidebar
- 💬 **Chat History** - Session-based conversation memory
- 🎯 **Smart Warnings** - Alerts when approaching context limits
- 🗑️ **Easy Reset** - One-click chat history clearing
- 📱 **Responsive Design** - Clean, professional appearance

### Console Interface (`main.py`)
- ⌨️ Simple command-line chat experience
- 🔄 Interactive input loop with `quit` and `clear` commands
- 💾 Same conversation capabilities as web version

### Core Functionality
- 🤖 **Local LLM** - Powered by Ollama (llama3.1:8b model)
- 🔗 **LangChain Integration** - Robust prompt chaining and message handling
- 📈 **Turn Management** - 10-turn conversation limit with warnings
- 🛡️ **Error Handling** - Graceful error messages and recovery
- ⚡ **Cached Initialization** - Optimized LLM loading

## 🚀 Quick Start

### Prerequisites

1. **Install Python 3.11 or higher**
2. **Install Ollama**
   ```bash
   # macOS
   brew install ollama

   # Linux
   curl -fsSL https://ollama.ai/install.sh | sh

   # Windows: Download from https://ollama.ai
   ```

3. **Pull the language model**
   ```bash
   ollama pull llama3.1:8b
   ```

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd langchain_streamlit
   ```

2. **Install dependencies with UV** (recommended)
   ```bash
   uv sync
   ```

   Or install with pip:
   ```bash
   pip install -e .
   ```

3. **Verify Ollama is running**
   ```bash
   ollama serve
   ```

### Running the Application

#### Web Interface (Recommended)

Launch the Streamlit web application:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

**Features of the web interface:**
- Professional gradient header
- Interactive chat interface with message bubbles
- Sidebar with real-time statistics
- Clear chat button
- Model information display

#### Console Interface

Run the command-line version:

```bash
python main.py
```

**Console commands:**
- Type your message and press Enter
- Type `clear` to reset conversation history
- Type `quit` to exit

## 📖 Usage

### Web Interface Guide

1. **Start a Conversation**
   - Type your message in the chat input
   - Press Enter or click send
   - AI response appears in green bubble

2. **Monitor Your Conversation**
   - Sidebar shows turns used and remaining
   - Warning appears when <2 turns left
   - Click "Clear Chat History" to start fresh

3. **System Prompt**
   - AI is configured as "helpful AI Assistant"
   - Maintains context across conversation turns

### Example Conversation Flow

```
You: What is machine learning?
AI: Machine learning is a subset of AI...

You: Give me a Python example
AI: Here's a simple example:
    ```python
    import numpy as np
    ...
    ```

You: Explain that code
AI: Let me break it down line by line...
```

## ⚙️ Configuration

### Model Settings

The application uses these default settings in both interfaces:

**`app.py:122` and `main.py:7`:**
```python
ChatOllama(
    model="llama3.1:8b",
    temperature=0.7
)
```

**To change the model:**
1. Edit both `app.py` and `main.py`
2. Replace `"llama3.1:8b"` with your preferred model
3. Pull the new model: `ollama pull <model-name>`

**Popular alternatives:**
- `llama3.1:70b` (larger, more capable)
- `codellama:7b` (specialized for code)
- `mistral:7b` (fast, efficient)

### Conversation Limits

**Max Turns:** 10 turns (20 messages total)

Located in both files:
```python
MAX_TURNS = 10
```

### Temperature

**Default:** 0.7 (balanced creativity and coherence)

Lower values (0.1-0.3) = more focused, deterministic
Higher values (0.8-1.0) = more creative, varied

## 📁 Project Structure

```
langchain_streamlit/
├── app.py                 # Streamlit web application
├── main.py               # Console-based chat interface
├── pyproject.toml        # Project dependencies
├── uv.lock              # UV lock file
├── CLAUDE.md            # Developer documentation
├── README.md            # This file
├── .env.example         # Environment variables template
├── .gitignore
├── .python-version
└── src/                 # Module structure (expandable)
    ├── __init__.py
    ├── config/          # Configuration modules
    ├── core/            # Core utilities
    ├── providers/       # LLM providers
    ├── api/             # API endpoints
    ├── models/          # Data models
    └── services/        # Business logic
```

## 📦 Dependencies

Core dependencies (see `pyproject.toml`):

- **langchain** (≥1.2.10) - LangChain framework
- **langchain-ollama** (≥1.0.1) - Ollama integration
- **ollama** (≥0.6.1) - Ollama Python client
- **streamlit** (≥1.55.0) - Web UI framework

Development tools:
- **uv** - Fast Python package manager

## 🛠️ Development

### Adding New Features

**Web Interface (app.py):**
- Custom CSS in `st.markdown()` blocks
- Session state management with `st.session_state`
- Caching with `@st.cache_resource` decorator

**Console Interface (main.py):**
- Simple input loop with command parsing
- Same LangChain chain as web version

### Code Architecture

**LangChain Chain:**
```python
ChatPromptTemplate.from_messages([
    ("system", "You are helpful AI Assistant"),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
]) | llm | StrOutputParser()
```

**Message Management:**
```python
chat_history.append(HumanMessage(content=question))
chat_history.append(AIMessage(content=response))
```

### Running in Development

1. Make changes to `app.py` or `main.py`
2. Test in Streamlit:
   ```bash
   streamlit run app.py
   ```
3. Test console version:
   ```bash
   python main.py
   ```

## 🐛 Troubleshooting

### Ollama Connection Issues

**Error:** `Connection error to Ollama`

**Solution:**
```bash
# Start Ollama service
ollama serve

# Verify model is installed
ollama list
ollama pull llama3.1:8b
```

### Model Not Found

**Error:** `model 'llama3.1:8b' not found`

**Solution:**
```bash
# Pull the required model
ollama pull llama3.1:8b

# List available models
ollama list
```

### Context Window Full

**Warning:** "Your 1 turn(s) left."

**Solution:**
- Click "Clear Chat History" (web) or type `clear` (console)
- Starts fresh conversation with empty context

### Port Already in Use

**Error:** `Port 8501 is already in use`

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

## 📝 License

MIT License - feel free to use this project for personal or commercial purposes.

## 🙏 Acknowledgments

- [LangChain](https://github.com/langchain-ai/langchain) - LLM application framework
- [Ollama](https://ollama.ai) - Run LLMs locally
- [Streamlit](https://streamlit.io) - Web app framework
- [Qwen](https://qwenlm.github.io) - Alibaba's language model

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues, questions, or suggestions, please open an issue in the repository.

---

**Made with ❤️ using LangChain, Ollama, and Streamlit**