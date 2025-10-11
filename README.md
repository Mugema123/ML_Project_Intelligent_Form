# Intelligent Form Agent

A production-ready, local-first multi-agent system for processing and analyzing various document formats using Ollama and Llama models.

## 🏗️ Project Structure

```
intelligent-form-agent/
├── config/
│   ├── __init__.py
│   └── settings.py          # Configuration and prompts
├── src/
│   ├── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── base_agent.py    # Base agent class
│   │   └── specialized_agents.py  # QA, Summary, Analysis agents
│   ├── graph/
│   │   ├── __init__.py
│   │   ├── state.py         # Graph state definition
│   │   ├── nodes.py         # Graph node implementations
│   │   ├── conditional_edges.py  # Routing logic
│   │   └── builder.py       # Graph construction
│   └── processing/
│       ├── __init__.py
│       ├── document_loader.py    # Universal document loader
│       └── vector_store.py       # Vector store management
├── main.py                  # Main application entry point
├── examples.py              # Example usage scenarios
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🚀 Features

- **Multi-Agent Architecture**: Specialized agents for QA, summarization, and analysis
- **Universal File Support**: PDF, DOCX, images (PNG, JPG), and 20+ more formats
- **Local Processing**: Runs entirely on your machine using Ollama
- **Privacy-First**: No data sent to external services
- **Production-Ready**: Clean architecture with proper separation of concerns

## 📋 Prerequisites

### 1. Ollama Setup
```bash
# Install Ollama from https://ollama.com/
# Pull required models
ollama pull llama3
ollama pull nomic-embed-text
```

### 2. Tesseract OCR
```bash
# Ubuntu/Debian
sudo apt-get install tesseract-ocr

# macOS
brew install tesseract
```

## 🛠️ Installation

1. **Clone or download the project**
2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Command Line Interface

```bash
# Basic usage
python main.py "What is the total amount?" data/invoice.pdf

# Multiple files
python main.py "Compare these contracts" data/contract1.pdf data/contract2.docx

# Image processing
python main.py "Extract information from this form" data/form.png
```

### Programmatic Usage

```python
from main import IntelligentFormAgent

# Create agent instance
agent = IntelligentFormAgent()

# Process documents
response = agent.process_documents(
    user_request="What is the invoice total?",
    document_paths=["data/invoice.pdf"]
)

print(response)
```

### Example Scenarios

Run the provided examples to see the system in action:

```bash
python examples.py
```

## 🔧 Configuration

Modify `config/settings.py` to customize:

- **LLM Model**: Change the Ollama model (default: llama3)
- **Embeddings Model**: Change the embeddings model (default: nomic-embed-text)
- **Chunk Settings**: Adjust text chunking parameters
- **Prompts**: Customize agent prompts for different behaviors

## 🏛️ Architecture

### Multi-Agent System

1. **Document Ingestion Agent**: Processes various file formats and creates vector embeddings
2. **Task Router**: Analyzes user requests and routes to appropriate specialist
3. **QA Agent**: Handles question-answering tasks
4. **Summarization Agent**: Generates document summaries
5. **Analysis Agent**: Performs multi-document comparative analysis
6. **Master Orchestrator**: Synthesizes final responses

### Processing Pipeline

1. **Document Loading**: Universal loader handles multiple formats
2. **Text Extraction**: Combines direct extraction and OCR as needed
3. **Chunking**: Splits documents into manageable pieces
4. **Embedding**: Creates vector representations using local models
5. **Retrieval**: Finds relevant context for user queries
6. **Generation**: Uses local LLM to generate responses

## 🧪 Testing

The system automatically handles various scenarios:

- **Single Document QA**: Direct questions about specific documents
- **Summarization**: Requests containing "summarize" or "summary"
- **Multi-Document Analysis**: Comparative questions with multiple files
- **Mixed Formats**: Processing different file types together

## 🔍 Troubleshooting

### Common Issues

1. **Ollama not found**: Ensure Ollama is installed and running
2. **Model not available**: Run `ollama pull llama3` and `ollama pull nomic-embed-text`
3. **Tesseract errors**: Install Tesseract OCR for image processing
4. **Import errors**: Ensure all dependencies are installed with `pip install -r requirements.txt`

### Performance Tips

- **Hardware**: More RAM and CPU cores improve processing speed
- **Model Selection**: Smaller models (llama3:8b) are faster but less capable
- **Chunk Size**: Adjust in `config/settings.py` based on document types

## 📄 Supported File Formats

- **PDFs**: Digital and scanned documents
- **Microsoft Word**: .docx files
- **Images**: .png, .jpg, .jpeg (with OCR)
- **Text Files**: .txt, .md
- **Web Content**: .html, .xml
- **Email**: .eml files
- **And many more** via the Unstructured library

## 🤝 Contributing

This is a production-ready codebase following best practices:

- **Modular Design**: Each component has a single responsibility
- **Type Hints**: Full type annotation for better code quality
- **Documentation**: Comprehensive docstrings and comments
- **Error Handling**: Robust error handling throughout
- **Extensibility**: Easy to add new agents or processing capabilities

## 📝 License

This project is designed for educational and research purposes. Please ensure compliance with the licenses of all dependencies, especially Ollama and the language models used.
