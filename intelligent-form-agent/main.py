# #!/usr/bin/env python3
# """
# Main entry point for the Intelligent Form Agent.
# """
# import os
# import warnings

# # 🧘 Disable TensorFlow & library logs
# os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"  # TensorFlow: 0=all, 1=info, 2=warning, 3=error
# warnings.filterwarnings("ignore")

# # 🛑 Disable unwanted LangChain or telemetry warnings
# os.environ["LANGCHAIN_TRACING_V2"] = "false"
# os.environ["LANGCHAIN_PROJECT"] = "none"
# os.environ["LANGCHAIN_API_KEY"] = "none"

# # Suppress Hugging Face transformers noise
# os.environ["TRANSFORMERS_VERBOSITY"] = "error"

# # Optional: disable Keras backend warnings
# os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

# import sys
# from typing import List

# # Add the src directory to the Python path
# sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

# from src.graph.builder import create_multi_agent_graph
# from src.graph.state import AgentState

# class IntelligentFormAgent:
#     """Main class for the Intelligent Form Agent."""

#     def __init__(self):
#         self.app = create_multi_agent_graph()

#     def process_documents(self, user_request: str, document_paths: List[str]) -> str:
#         """Process documents and return the final response."""
        
#         # Define the initial state
#         initial_state = {
#             "user_request": user_request,
#             "documents": document_paths,
#             "current_task": "",
#             "ingestion_complete": False,
#             "retriever": None,
#             "qa_result": {},
#             "summary_result": {},
#             "analysis_result": {},
#             "final_response": "",
#             "error": ""
#         }
        
#         # Run the graph
#         config = {"configurable": {"thread_id": "1"}}
        
#         try:
#             # Execute the multi-agent workflow
#             final_state = self.app.invoke(initial_state, config=config)
#             return final_state["final_response"]
#         except Exception as e:
#             return f"❌ System Error: {str(e)}"

# def main():
#     """Main function for command-line usage."""
#     if len(sys.argv) < 3:
#         print("Usage: python main.py '<question>' <file1> [file2] ...")
#         print("Example: python main.py 'What is the total amount?' data/invoice.pdf")
#         sys.exit(1)
    
#     question = sys.argv[1]
#     files = sys.argv[2:]
    
#     # Validate files exist
#     for file_path in files:
#         if not os.path.exists(file_path):
#             print(f"Error: File not found: {file_path}")
#             sys.exit(1)
    
#     # Create and run the agent
#     agent = IntelligentFormAgent()
#     response = agent.process_documents(question, files)
    
#     print("\n" + "="*60)
#     print("INTELLIGENT FORM AGENT RESPONSE")
#     print("="*60)
#     print(response)
#     print("="*60)

# if __name__ == "__main__":
#     main()

#!/usr/bin/env python3
"""
Main entry point for the Intelligent Form Agent.
"""
import os
import warnings
import time

# 🧘 Disable TensorFlow & library logs
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"  # TensorFlow: 0=all, 1=info, 2=warning, 3=error
warnings.filterwarnings("ignore")

# 🛑 Disable unwanted LangChain or telemetry warnings
os.environ["LANGCHAIN_TRACING_V2"] = "false"
os.environ["LANGCHAIN_PROJECT"] = "none"
os.environ["LANGCHAIN_API_KEY"] = "none"

# Suppress Hugging Face transformers noise
os.environ["TRANSFORMERS_VERBOSITY"] = "error"

# Optional: disable Keras backend warnings
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

import sys
from typing import List

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.graph.builder import create_multi_agent_graph
from src.graph.state import AgentState


class IntelligentFormAgent:
    """Main class for the Intelligent Form Agent."""

    def __init__(self):
        self.app = create_multi_agent_graph()

    def process_documents(self, user_request: str, document_paths: List[str]) -> str:
        """Process documents and return the final response."""

        # 🕒 Start timing
        overall_start = time.time()

        # Define the initial state
        initial_state = {
            "user_request": user_request,
            "documents": document_paths,
            "current_task": "",
            "ingestion_complete": False,
            "retriever": None,
            "qa_result": {},
            "summary_result": {},
            "analysis_result": {},
            "final_response": "",
            "error": ""
        }

        config = {"configurable": {"thread_id": "1"}}

        try:
            print("\n⏳ Starting Intelligent Form Agent workflow...\n")
            start_workflow = time.time()

            # Execute the multi-agent workflow
            final_state = self.app.invoke(initial_state, config=config)

            end_workflow = time.time()
            total_runtime = time.time() - overall_start

            print("\n⏱️  TIMER SUMMARY")
            print(f"   • Workflow execution time: {end_workflow - start_workflow:.2f} seconds")
            print(f"   • Total runtime: {total_runtime:.2f} seconds\n")

            return final_state["final_response"]

        except Exception as e:
            total_runtime = time.time() - overall_start
            print(f"\n❌ System Error after {total_runtime:.2f} seconds: {str(e)}")
            return f"❌ System Error: {str(e)}"


def main():
    """Main function for command-line usage."""
    if len(sys.argv) < 3:
        print("Usage: python main.py '<question>' <file1> [file2] ...")
        print("Example: python main.py 'What is the total amount?' data/invoice.pdf")
        sys.exit(1)

    question = sys.argv[1]
    files = sys.argv[2:]

    # Validate files exist
    for file_path in files:
        if not os.path.exists(file_path):
            print(f"Error: File not found: {file_path}")
            sys.exit(1)

    # Create and run the agent
    agent = IntelligentFormAgent()

    start_total = time.time()
    response = agent.process_documents(question, files)
    end_total = time.time()

    print("\n" + "=" * 60)
    print("INTELLIGENT FORM AGENT RESPONSE")
    print("=" * 60)
    print(response)
    print("=" * 60)
    print(f"\n🏁 TOTAL EXECUTION TIME: {end_total - start_total:.2f} seconds\n")


if __name__ == "__main__":
    main()
