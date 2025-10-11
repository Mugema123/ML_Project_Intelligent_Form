"""
Manages the creation and retrieval of the vector store.
"""

from typing import List
from langchain.schema.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter


from langchain_community.vectorstores import Chroma

from config.settings import EMBEDDINGS, VECTORSTORE_CHUNK_SIZE, VECTORSTORE_CHUNK_OVERLAP


class VectorStoreManager:
    """Handles the creation of the vector store and retriever."""

    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=VECTORSTORE_CHUNK_SIZE,
            chunk_overlap=VECTORSTORE_CHUNK_OVERLAP
        )

    def create_retriever(self, docs: List[Document]):
        """Create a retriever from a list of documents."""
        if not docs:
            print("[ERROR] No documents provided to vector store.")
            return None

        print("[DEBUG] Splitting documents into chunks...")
        chunks = self.text_splitter.split_documents(docs)
        print(f"[DEBUG] Created {len(chunks)} text chunks.")

        print("[DEBUG] Creating local vector store with embeddings...")
       
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=EMBEDDINGS,
             persist_directory=None
        )

        print("[DEBUG] Vector store created successfully.")
        print("[DEBUG] Creating retriever interface...")
        retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

        print("[DEBUG] Retriever created successfully.")
        return retriever
