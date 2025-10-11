"""
Universal document loader for processing various file formats.
"""

import os
import time
from typing import List
os.environ["PATH"] += os.pathsep + r"C:\Program Files\poppler-25.07.0\Library\bin"


from langchain.schema.document import Document
from unstructured.partition.auto import partition

class UniversalDocumentLoader:
    """A loader that can handle various file formats using 'unstructured'."""

    def load_documents(self, file_paths: List[str]) -> List[Document]:
        """Load and partition documents from a list of file paths."""
        all_docs = []
        print("[DEBUG] Starting document ingestion...")
        start_total = time.time()

        for file_path in file_paths:
            print(f"[DEBUG] Processing file: {file_path}")
            file_start = time.time()


            if not os.path.exists(file_path):
                print(f"Warning: File not found at {file_path}, skipping.")
                continue
            
            try:

                print("[DEBUG] → Running Unstructured partition() ...")
                # Use unstructured to partition the document with table extraction
                elements = partition(filename=file_path, pdf_infer_table_structure=True)

                print(f"[DEBUG] → partition() finished in {time.time() - file_start:.2f}s, elements: {len(elements)}")

                print("[DEBUG] → Combining extracted text ...")
                text = "\n\n".join([str(el) for el in elements])
                doc = Document(
                    page_content=text,
                    metadata={"source": os.path.basename(file_path)}
                )
                all_docs.append(doc)

                print(f"[DEBUG] ✅ Successfully loaded {file_path} in {time.time() - file_start:.2f}s")
                print(f"[DEBUG] Extracted text length: {len(text)} characters\n")


                print(f"Successfully loaded and partitioned {file_path}")
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
                
        print(f"[DEBUG] Finished loading all documents in {time.time() - start_total:.2f}s")
        return all_docs

