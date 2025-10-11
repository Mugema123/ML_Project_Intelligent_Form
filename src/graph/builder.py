"""
Builds the multi-agent graph with nodes and conditional edges.
"""

from langgraph.graph import StateGraph, END
from langgraph.checkpoint.sqlite import SqliteSaver

from .state import AgentState
from .nodes import (
    document_ingestion_node,
    task_router_node,
    qa_node,
    summarization_node,
    analysis_node,
    orchestrator_node
)
from .conditional_edges import should_continue_after_ingestion, route_to_agent

def create_multi_agent_graph():
    """Create and compile the multi-agent graph."""
    
    # Create the graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("ingestion", document_ingestion_node)
    workflow.add_node("task_router", task_router_node)
    workflow.add_node("qa", qa_node)
    workflow.add_node("summarization", summarization_node)
    workflow.add_node("analysis", analysis_node)
    workflow.add_node("orchestrator", orchestrator_node)
    
    # Set entry point
    workflow.set_entry_point("ingestion")
    
    # Add conditional edges
    workflow.add_conditional_edges(
        "ingestion",
        should_continue_after_ingestion,
        {
            "task_router": "task_router",
            "orchestrator": "orchestrator"
        }
    )
    
    workflow.add_conditional_edges(
        "task_router",
        route_to_agent,
        {
            "qa": "qa",
            "summarization": "summarization",
            "analysis": "analysis",
            "orchestrator": "orchestrator"
        }
    )
    
    # All specialized agents go to orchestrator
    workflow.add_edge("qa", "orchestrator")
    workflow.add_edge("summarization", "orchestrator")
    workflow.add_edge("analysis", "orchestrator")
    workflow.add_edge("orchestrator", END)
    
    # Compile with memory
    memory = SqliteSaver.from_conn_string(":memory:")
    return workflow.compile(checkpointer=memory)

