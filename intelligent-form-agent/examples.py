#!/usr/bin/env python3
"""
Example usage of the Intelligent Form Agent with various scenarios.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from main import IntelligentFormAgent

def run_example(description: str, question: str, files: list):
    """Run a single example scenario."""
    print(f"\n{'='*60}")
    print(f"EXAMPLE: {description}")
    print(f"{'='*60}")
    print(f"Question: {question}")
    print(f"Files: {files}")
    print("-" * 60)
    
    agent = IntelligentFormAgent()
    response = agent.process_documents(question, files)
    
    print("\n--- RESPONSE ---")
    print(response)
    print("\n" + "="*60)

def main():
    """Run all example scenarios."""
    
    print("🚀 Intelligent Form Agent - Example Scenarios")
    print("This demonstrates the multi-agent system with various file types and queries.")
    
    # Example 1: PDF Question Answering
    run_example(
        "PDF Invoice Analysis",
        "What is the total amount on this invoice?",
        ["data/invoice.pdf"]
    )
    
    # Example 2: DOCX Document Summarization
    run_example(
        "DOCX Contract Summary",
        "Please summarize this contract.",
        ["data/contract.docx"]
    )
    
    # Example 3: Image OCR and Analysis
    run_example(
        "Image Form Processing",
        "What information can you extract from this form?",
        ["data/form_image.png"]
    )
    
    # Example 4: Multi-Document Comparison
    run_example(
        "Multi-Document Analysis",
        "Compare the payment terms between these contracts.",
        ["data/contract1.pdf", "data/contract2.docx"]
    )
    
    # Example 5: Mixed Format Processing
    run_example(
        "Mixed Format Analysis",
        "What are the key differences between these documents?",
        ["data/invoice.pdf", "data/receipt.jpg", "data/contract.docx"]
    )

if __name__ == "__main__":
    main()
