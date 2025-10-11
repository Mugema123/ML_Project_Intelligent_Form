import streamlit as st
import os
import tempfile
import time
from main import IntelligentFormAgent

# --- App Config ---
st.set_page_config(
    page_title="Intelligent Form Agent",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Intelligent Form Agent")

st.markdown("""
<div class="info-box">
    <h4>🎯 What can this agent do?</h4>
    <ul>
        <li>📄 Process various document form formats</li>
        <li>💬 Answer questions about your forms</li>
        <li>📊 Generate summaries of form content</li>
        <li>🔍 Analyze multiple forms together for holistic insights</li>
    </ul>
</div>
""", unsafe_allow_html=True)



# --- Sidebar for settings ---
st.sidebar.header("⚙️ Settings")
st.sidebar.write("You can upload multiple files for Answering questions,Generating summaries, Analyzing/comparing multiple forms.")
st.sidebar.write("Supported formats: PDF, DOCX, PNG, JPG,...")

# --- File uploader ---
uploaded_files = st.file_uploader(
    "📤 Upload one or more form files",
    type=["pdf", "docx", "png", "jpg", "jpeg"],
    accept_multiple_files=True
)

# --- Question input ---
question = st.text_input("💬 Enter your question", placeholder="Example: Compare the requested procedures across all forms.")

# --- Run button ---
if st.button("🚀 Run Agent"):
    if not uploaded_files:
        st.warning("Please upload at least one file.")
    elif not question.strip():
        st.warning("Please enter a question.")
    else:
        # Save uploaded files to temporary directory
        with st.spinner("Processing your forms..."):
            start_time = time.time()
            temp_dir = tempfile.mkdtemp()
            file_paths = []

            for file in uploaded_files:
                temp_path = os.path.join(temp_dir, file.name)
                with open(temp_path, "wb") as f:
                    f.write(file.getbuffer())
                file_paths.append(temp_path)

            # Run your agent
            agent = IntelligentFormAgent()
            response = agent.process_documents(question, file_paths)

            elapsed = time.time() - start_time

        # --- Display results ---
        st.success("✅ Process Completed")
        st.write(f"⏱️ Execution time: {elapsed:.2f} seconds")

        st.subheader("🧩 Agent Response")
        st.markdown(response)

        # --- Optional: Show files processed ---
        with st.expander("📄 View Uploaded Files"):
            for path in file_paths:
                st.write(os.path.basename(path))
