
"""
Base class for specialized task agents.
"""

from typing import Dict, Any
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from config.settings import LLM


class LocalTaskAgent:
    """A base agent that runs tasks using a local LLM and a retriever."""

    def __init__(self, prompt_template: str):
        # Create a prompt template and processing chain
        self.prompt = ChatPromptTemplate.from_template(prompt_template)
        self.chain = self.prompt | LLM | StrOutputParser()

    def run(self, question: str, retriever) -> Dict[str, Any]:
        """Run the agent's task with the given question and retriever or document list."""
        if not retriever:
            return {"error": "Retriever not available."}

        try:
            print("[DEBUG] BaseAgent: Running task...")
            print(f"[DEBUG] Retriever type: {type(retriever)}")

            # ✅ Handle both retriever and list cases
            if isinstance(retriever, list):
                print("[DEBUG] Retriever is a list — using it directly.")
                relevant_docs = retriever
            else:
                print("[DEBUG] Retriever is a retriever — fetching relevant documents...")
                relevant_docs = retriever.get_relevant_documents(question)

            if not relevant_docs:
                return {"error": "No relevant documents found."}

            # Combine all context text
            context = "\n\n".join([doc.page_content for doc in relevant_docs])
            print(f"[DEBUG] Combined context length: {len(context)} characters")

            # Prepare and invoke the LLM chain
            print("[DEBUG] Sending prompt to local LLM...")
            result = self.chain.invoke({"context": context, "question": question})
            print("[DEBUG] Received response from LLM.")

            # Collect sources (unique filenames or metadata)
            sources = list(set([doc.metadata.get("source", "Unknown") for doc in relevant_docs]))

            return {
                "result": result.strip(),
                "sources": sources
            }

        except Exception as e:
            print(f"[ERROR] Exception in BaseAgent: {e}")
            return {"error": f"Agent execution error: {str(e)}"}
