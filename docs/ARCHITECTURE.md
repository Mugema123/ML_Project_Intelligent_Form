# 🧩 Architecture Overview

## 🧠 Intelligent Form Agent System Design

The **Intelligent Form Agent** is built around a modular, multi-agent architecture that combines document processing, language understanding, and intelligent task routing using **LangGraph** and **LangChain**.

---

## 🏗 High-Level Architecture

```mermaid
flowchart TD
    A[Form Upload / User Input] --> B[UniversalDocumentLoader]
    B --> C[VectorStoreManager]
    C --> D[Task Router]
    D -->|Summarize / Summary| E[Summarization Agent]
    D -->|Compare / Across / Both| F[Analysis Agent]
    D -->|Default| G[QA Agent]
    E --> H[Orchestrator]
    F --> H
    G --> H
    H --> I[Final Response → CLI / Streamlit UI]
```

---

## 🔄 Data Flow Description

1. **Document Ingestion**
   - The user uploads one or more forms (PDF, DOCX, or image).
   - The **UniversalDocumentLoader** extracts text using OCR (Tesseract) or native parsers.
   - The extracted text is split into chunks and passed to the **VectorStoreManager**.

2. **Vector Store Management**
   - Each document chunk is embedded using `nomic-embed-text` (via Ollama).
   - Chunks are stored in a **Chroma** vector database running in-memory (thread-safe).

3. **Task Routing**
   - The **Task Router Node** analyzes the user’s request and document count.
   - It automatically assigns one of three specialized agents:
     - `SummarizationAgent` — if the query includes “summarize” or “summary”.
     - `AnalysisAgent` — if multiple documents are uploaded and the query includes “compare”, “across”, or “difference”.
     - `QAAgent` — default for single-form or factual questions.

4. **Agent Execution**
   - Each agent inherits from a shared `LocalTaskAgent` base class.
   - Agents use tailored prompts and LLM chains to generate grounded responses.
   - The LLM (Llama3 via Ollama) combines retrieved document context with the query.

5. **Orchestration**
   - The **Orchestrator Node** aggregates agent results into a structured, user-facing response.
   - It also logs debug checkpoints and timing metrics for transparency.

6. **Streamlit UI Layer**
   - The user interacts with the system visually, uploading forms and asking questions.
   - Session memory retains previous document context for follow-up questions.
   - Responses and timings are displayed in real time.

---

## 🧩 Core Components

| Component | File | Responsibility |
|------------|------|----------------|
| **UniversalDocumentLoader** | `src/processing/document_loader.py` | Loads and partitions multi-format documents (PDF, DOCX, PNG, JPG) |
| **VectorStoreManager** | `src/processing/vector_store.py` | Embeds and stores chunks for retrieval (Chroma + Ollama embeddings) |
| **Task Router** | `src/graph/nodes.py` | Determines which agent to use based on user query |
| **QA Agent** | `src/agents/specialized_agents.py` | Answers factual questions about form content |
| **Summarization Agent** | `src/agents/specialized_agents.py` | Generates concise summaries for single forms |
| **Analysis Agent** | `src/agents/specialized_agents.py` | Compares procedures, diagnoses, and providers across forms |
| **Orchestrator Node** | `src/graph/nodes.py` | Synthesizes agent results into final response |
| **UI Layer (Streamlit)** | `ui_app.py` | Web interface for uploads, questions, and follow-ups |

---

## ⚙️ Design Patterns Used

| Pattern | Description |
|----------|-------------|
| **Chain of Responsibility** | Sequential graph nodes handle specialized tasks (loading → retrieval → reasoning). |
| **State Pattern** | Maintains contextual state through `AgentState` in LangGraph. |
| **Strategy Pattern** | Modular agent prompts allow adaptive LLM strategies. |
| **Template Method** | `LocalTaskAgent.run()` standardizes workflow across agents. |
| **Factory Pattern** | Document loader automatically detects file types and applies the right parser. |

---

## 🔬 Innovation Highlights by *Leonidas Mugema*

- **Thread-Safe Chroma Vector Store** – Reengineered for stable multi-thread Streamlit sessions.  
- **Intelligent Task Router** – Dynamic agent selection via intent-based NLP logic.  
- **Comprehensive Timer System** – Runtime and latency metrics embedded in CLI and UI.  
- **Debug-Oriented Architecture** – Rich logging for every agent and node stage.  

---

## 🧠 Technology Stack

| Category | Tools / Frameworks |
|-----------|--------------------|
| LLMs | Ollama (Llama3, Nomic Embeddings) |
| Framework | LangChain, LangGraph |
| Database | Chroma (in-memory vector store) |
| OCR / Parsing | Unstructured + Tesseract |
| Web UI | Streamlit |
| Testing | Unittest |
| Language | Python 3.10+ |

---

## 🧾 Example Workflow

1. User uploads `form1.pdf` and `form2.pdf` through Streamlit.  
2. Enters the query: *“Compare the diagnosis codes and review types across both forms.”*  
3. Task Router detects multiple documents → selects **Analysis Agent**.  
4. Agent retrieves relevant text, reasons contextually, and generates a comparison summary.  
5. Orchestrator formats and displays the result, including timing info.

---

**Developed by Leonidas Mugema**  
📍 Austin, Texas  
📧 [GitHub Profile](https://github.com/Mugema123)
