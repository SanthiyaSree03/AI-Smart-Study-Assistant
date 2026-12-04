
import streamlit as st
from modules.generative_ai import generate_explanation
from modules.ai_tutor import get_tutor_response
from modules.agent_workflow import handle_student_request

st.set_page_config(
    page_title="AI Smart Study Assistant",
    page_icon="📚",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #f8f7ff;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .stButton > button {
        background-color: #7563c9;
        color: white;
        border-radius: 10px;
        border: none;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #5e4bb5;
        color: white;
    }

    .app-subtitle {
        color: #77718d;
        font-size: 17px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize chat history
if "tutor_history" not in st.session_state:
    st.session_state.tutor_history = []

# Application heading
st.title("📚 AI Smart Study Assistant")

st.markdown(
    '<p class="app-subtitle">Your personal AI-powered learning companion.</p>',
    unsafe_allow_html=True
)

st.sidebar.title("📖 Navigation")

menu = st.sidebar.radio(
    "Choose a feature",
    [
        "AI Study Assistant",
        "AI Study Tutor",
        "AI Agent",
        "Text Analyzer"
    ]
)
# AI Study Assistant
if menu == "AI Study Assistant":

    st.header("✨ AI Study Assistant")

    st.write(
        "Enter any academic topic and get an easy-to-understand explanation."
    )

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Artificial Intelligence"
    )

    level = st.selectbox(
        "Choose your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("✨ Generate Explanation"):

        if topic.strip():

            try:
                with st.spinner("AI is preparing your explanation..."):

                    answer = generate_explanation(
                        topic.strip(),
                        level
                    )

                st.success("Explanation generated successfully!")

                st.subheader(f"📘 {topic.strip()}")
                st.markdown(answer)

            except Exception as e:
                st.error("Unable to generate the explanation.")
                st.write(f"Error: {e}")

        else:
            st.warning("Please enter a topic.")


# AI Study Tutor
elif menu == "AI Study Tutor":

    st.header("🤖 AI Study Tutor")

    st.write(
        "Ask academic questions and have a conversation with your AI tutor."
    )

    # Clear conversation
    if st.button("🗑️ Clear Chat"):

        st.session_state.tutor_history = []
        st.rerun()

    # Chat input
    question = st.chat_input("Ask your study question...")

    if question:

        try:
            with st.spinner("AI Tutor is thinking..."):

                answer = get_tutor_response(
                    question,
                    st.session_state.tutor_history
                )

            # Save conversation
            st.session_state.tutor_history.append({
                "role": "user",
                "content": question
            })

            st.session_state.tutor_history.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error("Unable to get a response from the AI Tutor.")
            st.write(f"Error: {e}")

    # Display conversation history
    if st.session_state.tutor_history:

        for message in st.session_state.tutor_history:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    else:
        st.info(
            "Hello! 👋 I'm your AI Study Tutor. "
            "Ask me anything about your academic subjects."
        )

# AI Agent
elif menu == "AI Agent":

    st.header("🧠 AI Study Agent")

    st.write(
        "Your AI agent can generate quizzes, create study plans, "
        "and explain academic concepts."
    )

    st.markdown("### What would you like the agent to do?")

    request = st.text_area(
        "Enter your request",
        placeholder="Example: Create 3 MCQs about Python"
    )

    if st.button("🚀 Run AI Agent"):

        if request.strip():

            try:
                with st.spinner("AI Agent is processing your request..."):

                    response = handle_student_request(
                        request.strip()
                    )

                st.success("Task completed!")

                st.markdown("### 📘 Agent Response")
                st.markdown(response)

            except Exception as e:
                st.error("Unable to process your request.")
                st.write(f"Error: {e}")

        else:
            st.warning("Please enter a request.")
            
# Text Analyzer
elif menu == "Text Analyzer":

    st.header("📝 Text Analyzer")

    st.write("Analyze your study material using AI.")

    text = st.text_area(
        "Enter your study material",
        placeholder="Paste your study notes here..."
    )

    st.info("Text Analyzer functionality will be implemented on Day 3.")

    if st.button("Analyze Text"):

        if text.strip():
            st.warning("Text Analyzer is not connected yet.")
        else:
            st.warning("Please enter some text.")

st.divider()

st.caption("AI Smart Study Assistant | Python + Streamlit + Ollama")
