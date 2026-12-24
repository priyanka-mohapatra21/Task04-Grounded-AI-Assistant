
import streamlit as st

from knowledge_base import KnowledgeBase
from guardrails import check_guardrails
from token_tracker import TokenTracker


st.set_page_config(
    page_title="Grounded AI Assistant",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 College Student Help Assistant")

st.write(
    "Ask questions about attendance, examinations, "
    "assignments, library and college life."
)

# Initialize components
@st.cache_resource
def load_components():
    knowledge = KnowledgeBase("data/knowledge.txt")
    tracker = TokenTracker()
    return knowledge, tracker


knowledge, tracker = load_components()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Accept user question
question = st.chat_input("Ask your college-related question...")

if question:

    with st.chat_message("user"):
        st.write(question)

    allowed, message = check_guardrails(question)

    if not allowed:
        response = message

    else:
        answer, score = knowledge.search(question)

        if answer and score >= 0.10:
            response = answer
        else:
            response = (
                "I couldn't find this information "
                "in my college knowledge base."
            )

    # Track usage
    tracker.track(question, response)

    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

# Sidebar
with st.sidebar:
    st.header("📊 Usage Statistics")

    stats = tracker.get_summary()

    st.metric("Total Requests", stats["total_requests"])
    st.metric("Input Tokens (estimated)", stats["input_tokens"])
    st.metric("Output Tokens (estimated)", stats["output_tokens"])
    st.metric("Total Tokens (estimated)", stats["total_tokens"])

    st.write("Estimated API Cost: ₹0 (local application)")
    
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
