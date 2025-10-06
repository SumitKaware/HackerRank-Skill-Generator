from llama_index.core.base.base_query_engine import BaseQueryEngine
import os
from llama_index import VectorStoreIndex
from llama_index import SimpleDirectoryReader, StorageContext, load_index_from_storage

# 👇 Dummy engine replacement
class DummyEngine(BaseQueryEngine):
    def __init__(self):
        super().__init__(callback_manager=None)
        self.name = "dummy_engine"

    def query(self, query_text: str):
        from llama_index.core.base.response.schema import Response
        return Response(
            response=f"[DummyEngine] I received your query: '{query_text}'. "
                     f"No real engine is configured yet."
        )

    async def aquery(self, query_text: str):
        return self.query(query_text)

    async def _aquery(self, query_bundle):
        # Dummy implementation for abstract method
        from llama_index.core.base.response.schema import Response
        return Response(
            response=f"[DummyEngine] _aquery called with: '{query_bundle.query_str}'. "
                     f"No real engine is configured yet."
        )

    def _get_prompt_modules(self):
        # Dummy implementation for abstract method
        return {}

    def _query(self, query_bundle):
        # Dummy implementation for abstract method
        from llama_index.core.base.response.schema import Response
        return Response(
            response=f"[DummyEngine] _query called with: '{query_bundle.query_str}'. "
                     f"No real engine is configured yet."
        )
    def get_index(data, index_name):
    # Check if the index already exists
    if os.path.exists(index_name):
        # Load the index from storage
        storage_context = StorageContext.from_defaults(persist_dir=index_name)
        index = load_index_from_storage(storage_context)
    else:
        # Create a new index from documents
        documents = data
        index = VectorStoreIndex.from_documents(documents=documents, show_progress=True)
        index.storage_context.persist(persist_dir=index_name)
    return index


