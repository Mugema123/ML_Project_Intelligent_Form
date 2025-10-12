# Intelligent Form Agent  

**Developed by [Leonidas Mugema](https://github.com/Mugema123)**  
_M.Sc. in Electrical & Computer Engineering (Carnegie Mellon University)_  
_M.Sc. in Business Analytics (Emory University)_

---

## Overview  
The **Intelligent Form Agent** is a production-ready, local-first multi-agent system designed to extract, read, and understand diverse forms.
It processes both structured and unstructured data using a **universal document loader**, then performs **question answering, summarization, and multi-document analysis** through specialized agents.
The system leverages **Retrieval-Augmented Generation (RAG)**, combining **vector-based retrieval** with **graph-based orchestration** through **LangChain** and **LangGraph** to ensure responses are accurate, explainable, and contextually grounded in the source documents.
Built with a **clean, modular architecture, an interactive Streamlit interface,** and powered by **local LLMs** via **Ollama**, it enables intelligent, privacy-preserving document understanding.

---

## Features
- Multi-Agent Orchestration — QA, Summarization, and Analysis agents coordinated by an intelligent orchestrator.  
- Dynamic Task Routing — Automatically chooses the right agent based on user intent (“summarize”, “compare”, etc.).  
- Universal Document Loader — Processes forms: PDF, DOCX, images,.. via OCR (Tesseract).  
- Interactive Streamlit UI — Upload forms, ask questions, and follow up without re-uploading.  
- Thread-Safe In-Memory Vector Store — Optimized Chroma integration for Streamlit concurrency.  
- Performance Timers & Debug Logs — Real-time progress tracking for every stage.  
- Local Privacy — Runs completely offline with Ollama models (no external API calls).  

---


## Processing Pipeline
1. **Document Loading**: Universal loader handles multiple formats
2. **Text Extraction**: Combines direct extraction and OCR as needed
3. **Chunking**: Splits documents into manageable pieces
4. **Embedding**: Creates vector representations using local models
5. **Retrieval**: Finds relevant context for user queries
6. **Generation**: Uses local LLM to generate responses

---

## Project Structure
```
intelligent-form-agent/
├── config/                  # Configuration and prompt settings
│   └── settings.py
├── src/
│   ├── agents/              # Base and specialized agent classes
│   ├── graph/               # Workflow orchestration & routing
│   └── processing/          # Document loading & vector management
├── main.py                  # CLI entry point (timers, orchestration)
├── ui_app.py                # Streamlit interface with follow-up Q&A
├── tests/                   # Unit & routing tests
└── README.md                  
└── docs/
    └──architecture.md

```

---

## Installation
```bash
# Clone repo
git clone https://github.com/Mugema123/Autonomize_ML_Assignment.git
cd Autonomize_ML_Assignment

# Install dependencies
pip install -r requirements.txt

# Pull Ollama models
ollama pull llama3
ollama pull nomic-embed-text
```

Install Tesseract OCR:
```bash
sudo apt install tesseract-ocr

# macOS
brew install tesseract

# Windows
1. Download the Tesseract installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (it will install to C:\Program Files\Tesseract-OCR by default)
3. Add the installation path to your system environment variable PATH: C:\Program Files\Tesseract-OCR
4. Verify installation:
tesseract --version
```

---

## Usage

### CLI Mode
```bash
# Summarize one form
python main.py "Summarize this authorization request form." data/1.png

# Compare multiple forms
python main.py "Compare the review types, diagnosis codes, and procedures across forms." data/1.png data/2.png
```

### Streamlit Web App
```bash
streamlit run ui_app.py
```
Upload forms, type your question, and follow up in real time.

---

## Demo Scenarios

### Single-Form Example (QA)
**Form:** Texas Prior Authorization Request Form (data/1.png)  

User: “What services or procedures are requested in this form?”  
Agent (QA):  
![Intelligent Form Agent Demo](data/QA.PNG)  

---

### Single-Form Example (QA)
**Form:** Texas Prior Authorization Request Form (data/form1.pdf)  

User: “What is the patient’s name and date of birth on this form?”  
Agent (QA):  
![Intelligent Form Agent Demo](data/QA2.PNG)  

---

### Single-Form Example (“Summarization")
**Form:** Texas Prior Authorization Request Form (data/1.png)  

User: “Summarize the key details of the patient, provider, and requested procedures.”  
Agent (Summarize):  
![Intelligent Form Agent Demo](data/Summarize.PNG)  

---


### Multi-Form Comparison Example (Analysis Agent)
**Forms:** data/1.png and data/2.png  

User: “Compare the review types, diagnosis codes, and procedures across forms.”  
Agent (Analysis):  
![Intelligent Form Agent Demo](data/Analysis.PNG)  

---

## Architecture Summary
Each request flows through these layers:
```
[Document Loader] → [Vector Store Manager] → [Task Router] → 
   ├── QA Agent
   ├── Summarization Agent
   └── Analysis Agent
→ [Orchestrator] → Final Response
```
Implemented using LangGraph + LangChain with stateful orchestration.

---

## Testing
```bash
python -m unittest discover -s tests -v
```
### Key Tests
- test_task_routing.py – verifies the orchestrator triggers the correct agent  
- test_pipeline.py – end-to-end functional validation (loading → embedding → response)

---

## Evaluation Summary

The Intelligent Form Agent was rigorously evaluated through functional, performance, and unit testing.  

- **Functional Evaluation:**  
  Verified agent routing and reasoning accuracy using multiple real-world forms (`1.png`, `2.png`, `Texas.pdf`) across QA, Summarization, and Analysis tasks.  
  Each query triggered the correct agent, confirming reliable task orchestration.  

- **Unit Testing:**  
  Implemented comprehensive tests (`test_task_routing.py`, `test_pipeline.py`) to validate workflow integrity, document ingestion, and retriever creation.  

- **Performance Evaluation:**  
  Runtime metrics  were captured via integrated timers and `[DEBUG]` logs to ensure efficiency and transparency.  

Overall, the system meets all required evaluation standards, demonstrating functional correctness, stability, and responsiveness of the multi-agent workflow.
 
---

## 🚀 Creativity & Innovations  

- 🧠 **Retrieval-Augmented Generation (RAG) Integration** — Implemented a full RAG pipeline combining Ollama embeddings, Chroma retrieval, and LLM reasoning to generate grounded, explainable responses.  
- ⚙️ **Dynamic Multi-Agent Routing** — Designed an intelligent task router that automatically assigns QA, Summarization, or Analysis agents based on user intent and document context.  
- 💬 **Streamlit Interactive UI with Memory** — Developed a local, privacy-preserving Streamlit interface that supports form uploads, contextual Q&A.  
- 🕒 **Performance Monitoring System** — Added detailed runtime timers and  [DEBUG] checkpoints for every pipeline stage
- 🧩 **Universal Document Loader with OCR** — Built a flexible ingestion layer using Tesseract and Unstructured to process PDFs, DOCX, images,.., enabling both structured and unstructured data handling.  

---

## Author
**Developed by Leonidas Mugema**  
Austin, Texas  
[GitHub Profile](https://github.com/Mugema123)
