"""
Defines the nodes for the multi-agent graph.
"""

from typing import Dict, Any

from .state import AgentState
from src.processing.document_loader import UniversalDocumentLoader
from src.processing.vector_store import VectorStoreManager
from src.agents.specialized_agents import qa_agent, summarization_agent, analysis_agent

# Initialize processing modules
doc_loader = UniversalDocumentLoader()
vector_store_manager = VectorStoreManager()

def document_ingestion_node(state: AgentState) -> Dict[str, Any]:
    """Process and ingest documents."""
    print("🔄 Ingestion Agent: Processing documents...")
    docs = doc_loader.load_documents(state["documents"])
    if not docs:
        return {"error": "No documents were successfully loaded.", "ingestion_complete": False}
    
    retriever = vector_store_manager.create_retriever(docs)
    if not retriever:
        return {"error": "Failed to create retriever.", "ingestion_complete": False}
    
    return {"ingestion_complete": True, "retriever": retriever}

def task_router_node(state: AgentState) -> Dict[str, Any]:
    """Route to the appropriate task agent."""
    print("🎯 Task Router: Analyzing request...")
    request = state["user_request"].lower()
    num_docs = len(state["documents"])
    task = "qa"
    if "summarize" in request or "summary" in request:
        task = "summarization"
    elif num_docs > 1 and any(word in request for word in ["compare", "across", "both", "difference"]):
        task = "analysis"
    print(f"📍 Routing to: {task}")
    return {"current_task": task}

def qa_node(state: AgentState) -> Dict[str, Any]:
    """Handle question-answering tasks."""
    print("❓ QA Agent: Answering question...")
    print("[DEBUG] → Entering QA Agent")
    print("[DEBUG] Retriever type:", type(state["retriever"]))
    result = qa_agent.run(state["user_request"], state["retriever"])
    return {"qa_result": result} if "error" not in result else {"error": result["error"]}

def summarization_node(state: AgentState) -> Dict[str, Any]:
    """Handle summarization tasks."""
    print("📝 Summarization Agent: Generating summary...")
    print("[DEBUG] → Entering Summarization Agent")
    result = summarization_agent.run("Summarize the documents.", state["retriever"])
    return {"summary_result": result} if "error" not in result else {"error": result["error"]}

def analysis_node(state: AgentState) -> Dict[str, Any]:
    """Handle multi-form analysis tasks."""
    print("🔍 Analysis Agent: Performing multi-form analysis...")
    print("[DEBUG] → Entering Analysis Agent")
    result = analysis_agent.run(state["user_request"], state["retriever"])
    return {"analysis_result": result} if "error" not in result else {"error": result["error"]}

def orchestrator_node(state: AgentState) -> Dict[str, Any]:
    """Orchestrate the final response."""
    print("🎭 Master Orchestrator: Synthesizing final response...")
    if state.get("error"):
        final_response = f"❌ Error: {state['error']}"
    elif state.get("qa_result"):
        res = state["qa_result"]
        final_response = f"**Answer:** {res['result']}\n\n**Sources:** {res['sources']}"
    elif state.get("summary_result"):
        res = state["summary_result"]
        final_response = f"**Summary:**\n{res['result']}\n\n**Sources:** {res['sources']}"
    elif state.get("analysis_result"):
        res = state["analysis_result"]
        final_response = f"**Analysis:**\n{res['result']}\n\n**Sources:** {res['sources']}"
    else:
        final_response = "❌ Unable to process the request."
    print("✅ Final response ready")
    return {"final_response": final_response}

