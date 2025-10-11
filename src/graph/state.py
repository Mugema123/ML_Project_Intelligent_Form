"""
Defines the state for the multi-agent graph.
"""

from typing import List, Dict, Any, TypedDict

class AgentState(TypedDict):
    """Defines the state of our multi-agent system."""
    user_request: str
    documents: List[str]
    current_task: str
    ingestion_complete: bool
    retriever: Any  # To hold the retriever object
    qa_result: Dict[str, Any]
    summary_result: Dict[str, Any]
    analysis_result: Dict[str, Any]
    final_response: str
    error: str

