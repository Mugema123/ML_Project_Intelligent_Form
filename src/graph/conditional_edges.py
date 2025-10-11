"""
Defines the conditional logic for the multi-agent graph.
"""

from .state import AgentState

def should_continue_after_ingestion(state: AgentState) -> str:
    """Decide whether to continue after document ingestion."""
    return "task_router" if state.get("ingestion_complete") else "orchestrator"

def route_to_agent(state: AgentState) -> str:
    """Route to the appropriate specialized agent."""
    return state.get("current_task", "orchestrator")

