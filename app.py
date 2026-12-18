
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables from the same folder as app.py
from pathlib import Path

ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=ENV_PATH)

# Streamlit page configuration
st.set_page_config(
    page_title="IntelliChat | AI Assistant",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Default assistant instructions
DEFAULT_INSTRUCTIONS = (
    "You are IntelliChat, a helpful, clear, and friendly AI assistant. "
    "Explain complex topics in simple language and use examples when useful."
)


# --------------------------------------------------
# GEMINI API CLIENT
# --------------------------------------------------

def get_client():
    api_key = os.getenv("GEMINI_API_KEY", "")

    if not api_key:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            api_key = ""

    if not api_key:
        return None

    return genai.Client(api_key=api_key)


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "total_prompt_tokens" not in st.session_state:
    st.session_state.total_prompt_tokens = 0

if "total_completion_tokens" not in st.session_state:
    st.session_state.total_completion_tokens = 0

if "request_count" not in st.session_state:
    st.session_state.request_count = 0


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .main {
        background: #0e1117;
    }

    .block-container {
        max-width: 1050px;
        padding-top: 2rem;
    }

    .hero {
        padding: 1.4rem 1.6rem;
        border: 1px solid #303846;
        border-radius: 18px;
        background: linear-gradient(135deg, #172033, #111827);
        margin-bottom: 1.2rem;
    }

    .hero h1 {
        margin: 0;
        font-size: 2.1rem;
    }

    .hero p {
        color: #b8c2d1;
        margin: .45rem 0 0 0;
    }

    div[data-testid="stChatMessage"] {
        border: 1px solid #283244;
        border-radius: 14px;
        padding: .5rem;
    }

    .small-note {
        color: #9aa7b8;
        font-size: .85rem;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR SETTINGS
# --------------------------------------------------

with st.sidebar:

    st.title("💬 IntelliChat")
    st.caption("Your personal AI conversation space")

    st.divider()

    st.subheader("⚙️ Assistant settings")

    # Gemini model selection
    model = st.selectbox(
    "Model",
    options=[
        "gemini-3.5-flash-lite"
    ],
    index=0,
    help="Choose a Gemini model available to your API account."
)

    # Custom instructions
    instructions = st.text_area(
        "Custom instructions",
        value=DEFAULT_INSTRUCTIONS,
        height=145,
        help="These instructions guide the assistant throughout this conversation."
    )

    # Creativity setting
    temperature = st.slider(
        "Creativity",
        0.0,
        1.0,
        0.7,
        0.1
    )

    # Response token limit
    max_tokens = st.slider(
        "Maximum response tokens",
        100,
        2000,
        800,
        100
    )

    st.divider()

    # New conversation
    if st.button("＋ New conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    # Session usage
    st.subheader("📊 Session usage")

    st.metric(
        "Requests",
        st.session_state.request_count
    )

    st.metric(
        "Prompt tokens",
        st.session_state.total_prompt_tokens
    )

    st.metric(
        "Response tokens",
        st.session_state.total_completion_tokens
    )

    st.caption(
        "Token totals are reported by the API. "
        "They are not a currency-cost estimate."
    )

    # Reset usage
    if st.button("Reset usage counters", use_container_width=True):

        st.session_state.total_prompt_tokens = 0
        st.session_state.total_completion_tokens = 0
        st.session_state.request_count = 0

        st.rerun()


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>✨ IntelliChat</h1>
    <p>An AI assistant built with Python, Google Gemini API, and Streamlit.</p>
</div>
""", unsafe_allow_html=True)

st.write(
    "Ask a question, explore an idea, or use the assistant to help with your work."
)


# --------------------------------------------------
# INITIALIZE GEMINI CLIENT
# --------------------------------------------------

client = get_client()

if client is None:

    st.warning(
        "Gemini API key not found. Add GEMINI_API_KEY "
        "to your local .env file or to Streamlit "
        "Community Cloud → App settings → Secrets."
    )


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

prompt = st.chat_input(
    "Message IntelliChat…",
    disabled=(client is None)
)


# --------------------------------------------------
# GEMINI RESPONSE GENERATION
# --------------------------------------------------

if prompt:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        response_area = st.empty()

        try:

            with st.spinner("Thinking…"):

                # Convert chat history into Gemini format
                api_messages = [
                    {
                        "role": (
                            "model"
                            if item["role"] == "assistant"
                            else "user"
                        ),
                        "parts": [
                            {"text": item["content"]}
                        ]
                    }
                    for item in st.session_state.messages
                ]

                # Generate Gemini response
                response = client.models.generate_content(
                    model=model,
                    contents=api_messages,
                    config=genai.types.GenerateContentConfig(
                        system_instruction=instructions,
                        temperature=temperature,
                        max_output_tokens=max_tokens,
                    )
                )

            # Extract response
            answer = response.text or (
                "I couldn't generate a response."
            )

            response_area.markdown(answer)

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

            # Track token usage
            usage = response.usage_metadata

            if usage:

                st.session_state.total_prompt_tokens += (
                    usage.prompt_token_count or 0
                )

                st.session_state.total_completion_tokens += (
                    usage.candidates_token_count or 0
                )

            # Track successful requests
            st.session_state.request_count += 1

        except Exception as exc:

            response_area.error(
                "The request could not be completed. "
                "Check your Gemini API key, model access, "
                "internet connection, and API quota, then try again."
            )

            st.caption(
                f"Technical detail: {type(exc).__name__}: {exc}"
            )

            # Remove failed user message
            if (
                st.session_state.messages
                and st.session_state.messages[-1]["role"] == "user"
            ):
                st.session_state.messages.pop()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    '<p class="small-note">Built as a learning project. '
    'AI responses can be inaccurate; verify important information independently.</p>',
    unsafe_allow_html=True
)
