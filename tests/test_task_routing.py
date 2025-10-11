import unittest
from src.graph.nodes import task_router_node
from src.graph.state import AgentState

class TestTaskRouting(unittest.TestCase):
    """Unit tests to ensure the Orchestrator routes to the correct agent."""

    def test_qa_agent_single_doc(self):
        """Default behavior with a single document and general question."""
        state = AgentState(
            user_request="What services or procedures are requested in this form?",
            documents=["data/1.png"]
        )
        result = task_router_node(state)
        self.assertEqual(result["current_task"], "qa")

    def test_summarization_agent_keyword(self):
        """Should trigger Summarization Agent when 'summarize' is in request."""
        state = AgentState(
            user_request="Please summarize the key details of this authorization form.",
            documents=["data/1.png"]
        )
        result = task_router_node(state)
        self.assertEqual(result["current_task"], "summarization")

    def test_analysis_agent_multiple_docs(self):
        """Should trigger Analysis Agent for multi-form comparison requests."""
        state = AgentState(
            user_request="Compare the review types, diagnosis codes, and procedures across forms.",
            documents=["data/1.png", "data/2.png"]
        )
        result = task_router_node(state)
        self.assertEqual(result["current_task"], "analysis")

    def test_default_to_qa(self):
        """Should default to QA when no keywords match and multiple docs provided."""
        state = AgentState(
            user_request="Explain the contents of these forms.",
            documents=["data/1.png", "data/2.png"]
        )
        result = task_router_node(state)
        # If no keywords like "compare" or "summarize", still defaults to QA
        self.assertEqual(result["current_task"], "qa")

if __name__ == "__main__":
    unittest.main()
