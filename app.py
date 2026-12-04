
import streamlit as st
from modules.generative_ai import generate_explanation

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

    st.write("Ask questions and get help with your studies.")

    question = st.text_area(
        "Ask your question",
        placeholder="Example: What is machine learning?"
    )

    st.info("AI Tutor functionality will be implemented on Day 2.")

    if st.button("Ask AI Tutor"):
        if question.strip():
            st.warning("AI Tutor is not connected yet.")
        else:
            st.warning("Please enter a question.")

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
