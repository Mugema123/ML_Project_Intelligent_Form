"""
Initializes the specialized agents for QA, summarization, and analysis.
"""

from .base_agent import LocalTaskAgent
from config.settings import QA_PROMPT, SUMMARY_PROMPT, ANALYSIS_PROMPT

# Initialize the specialized agents
qa_agent = LocalTaskAgent(QA_PROMPT)
summarization_agent = LocalTaskAgent(SUMMARY_PROMPT)
analysis_agent = LocalTaskAgent(ANALYSIS_PROMPT)

