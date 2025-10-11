'''
Core settings and configuration for the Intelligent Form Agent.
'''

from langchain_community.chat_models import ChatOllama
from langchain_community.embeddings import OllamaEmbeddings

# --- LLM and Embeddings Configuration ---

# Initialize the local language model
# Make sure Ollama is running with 'llama3' model
LLM = ChatOllama(model="llama3", temperature=0)

# Initialize the local embeddings model
# Make sure Ollama is running with 'nomic-embed-text' model
EMBEDDINGS = OllamaEmbeddings(model="nomic-embed-text")

# --- Vector Store Configuration ---

VECTORSTORE_CHUNK_SIZE = 2000
VECTORSTORE_CHUNK_OVERLAP = 200

# --- Agent Prompts ---

QA_PROMPT = """
You are an expert form analyst. Answer the question based only on the provided context.
If you cannot find the answer in the context, state that the information is not available in the documents.

Context:
{context}

Question: {question}

Answer:"""

SUMMARY_PROMPT = """
You are an expert document summarizer. Provide a concise and informative summary 
of the key information in the following document(s). Focus on key information, purpose, and important details.

Context:
{context}

Question: {question}

Summary:"""

ANALYSIS_PROMPT = """
You are an expert multi-document analyst. Analyze the provided documents to answer 
the question. Look for patterns, differences, relationships, and synthesize information 
across all forms.

Documents Content:
{context}

Question: {question}

Multi-Document Analysis:"""

