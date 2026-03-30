import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage, trim_messages
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

# Page configuration
st.set_page_config(
    page_title="AI Assistant Chat",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling
st.markdown("""
<style>
    /* Main header styling */
    .main-header {
        background: linear-gradient(90deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .main-header h1 {
        color: white;
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }

    .main-header p {
        color: #e0e7ff;
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
    }

    /* Chat message styling */
    .chat-message {
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }

    .user-message {
        background-color: #eff6ff;
        border-left: 4px solid #3b82f6;
    }

    .assistant-message {
        background-color: #f0fdf4;
        border-left: 4px solid #10b981;
    }

    /* Footer styling */
    .main-footer {
        text-align: center;
        padding: 1.5rem;
        margin-top: 3rem;
        background-color: #f8fafc;
        border-radius: 10px;
        color: #64748b;
        font-size: 0.9rem;
    }

    /* Status indicators */
    .status-card {
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        text-align: center;
    }

    .status-success {
        background-color: #dcfce7;
        color: #166534;
    }

    .status-warning {
        background-color: #fef3c7;
        color: #854d0e;
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(59, 130, 246, 0.4);
    }

    /* Input styling */
    .stTextInput > div > div > input {
        border: 2px solid #e2e8f0;
        border-radius: 8px;
        padding: 0.75rem;
        font-size: 1rem;
    }

    .stTextInput > div > div > input:focus {
        border-color: #3b82f6;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize LangChain components
@st.cache_resource
def initialize_llm():
    return ChatOllama(
        model="llama3.1:8b",
        temperature=0.7
    )

@st.cache_resource
def create_chain():
    llm = initialize_llm()
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are helpful AI Assistant"),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{question}")
        ]
    )
    return prompt | llm | StrOutputParser()

# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "chain" not in st.session_state:
    st.session_state.chain = create_chain()

MAX_TURNS = 10

def get_chat_response(question):
    """Get response from the chat model"""
    current_turns = len(st.session_state.chat_history) // 2

    if current_turns >= MAX_TURNS:
        return (
            "⚠️ Context window is full\n\n"
            "The AI may not follow our previous thread properly.\n"
            "Please clear the chat to start a new conversation."
        )

    try:
        response = st.session_state.chain.invoke({
            "question": question,
            "chat_history": st.session_state.chat_history
        })

        st.session_state.chat_history.append(HumanMessage(content=question))
        st.session_state.chat_history.append(AIMessage(content=response))

        remaining = MAX_TURNS - (current_turns + 1)
        if remaining <= 2:
            response += f"\n\n⚡ Your {remaining} turn(s) left."

        return response
    except Exception as e:
        return f"❌ Error: {str(e)}"

def clear_chat():
    """Clear chat history"""
    st.session_state.chat_history = []
    st.session_state.pop("chat_response", None)

# Header
st.markdown("""
<div class="main-header">
    <h1>🤖 AI Assistant Chat</h1>
    <p>Powered by LangChain & Ollama • Your intelligent conversation partner</p>
</div>
""", unsafe_allow_html=True)

# Sidebar controls
with st.sidebar:
    st.markdown("### 💬 Chat Controls")
    st.markdown("---")

    # Chat statistics
    current_turns = len(st.session_state.chat_history) // 2
    remaining = MAX_TURNS - current_turns

    st.markdown("#### 📊 Statistics")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="status-card">
            <strong>Turns Used</strong><br>
            <span style="font-size: 1.5rem; font-weight: bold;">{current_turns}</span>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="status-card">
            <strong>Remaining</strong><br>
            <span style="font-size: 1.5rem; font-weight: bold;">{remaining}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # Clear chat button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        clear_chat()
        st.rerun()

    # Model info
    st.markdown("#### ℹ️ Model Info")
    st.info(f"**Model:** llama3.1:8b\n\n**Temperature:** 0.7\n\n**Max Turns:** {MAX_TURNS}")

# Main chat interface
st.markdown("### 💭 Conversation")

# Display chat history
if st.session_state.chat_history:
    for message in st.session_state.chat_history:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.markdown(f"""
                <div class="chat-message user-message">
                    {message.content}
                </div>
                """, unsafe_allow_html=True)
        elif isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.markdown(f"""
                <div class="chat-message assistant-message">
                    {message.content}
                </div>
                """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div style="text-align: center; padding: 3rem; color: #94a3b8;">
        <p style="font-size: 1.2rem;">👋 Start a conversation with the AI Assistant!</p>
        <p>Ask any question to begin.</p>
    </div>
    """, unsafe_allow_html=True)

# Chat input
st.markdown("---")
user_input = st.chat_input("Type your message here...")

if user_input:
    with st.chat_message("user"):
        st.markdown(f"""
        <div class="chat-message user-message">
            {user_input}
        </div>
        """, unsafe_allow_html=True)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            response = get_chat_response(user_input)
            st.markdown(f"""
            <div class="chat-message assistant-message">
                {response}
            </div>
            """, unsafe_allow_html=True)

    # Rerun to update sidebar stats
    st.rerun()

# Footer
st.markdown("""
<div class="main-footer">
    <p><strong>AI Assistant Chat</strong></p>
    <p>Built with ❤️ using LangChain, Ollama, and Streamlit</p>
    <p style="font-size: 0.8rem; margin-top: 0.5rem;">Clear chat to start fresh • Max conversation turns: {}</p>
</div>
""".format(MAX_TURNS), unsafe_allow_html=True)