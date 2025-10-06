from unittest.mock import patch
from llama_index.core.llms import LLM
from llama_index.core.embeddings import BaseEmbedding
from llama_index.core.llms import ChatResponse


class MockLLM(LLM):
    """Mock LLM that conforms to the LLM interface."""

    @property
    def metadata(self):
        return {}

    def chat(self, messages, **kwargs):
        return ChatResponse(message=...)

    def stream_chat(self, messages, **kwargs):
        yield from []

    def complete(self, prompt, **kwargs):
        return ""

    def stream_complete(self, prompt, **kwargs):
        yield from []

    async def achat(self, messages, **kwargs):
        return ChatResponse(message=...)

    async def astream_chat(self, messages, **kwargs):
        pass

    async def acomplete(self, prompt, **kwargs):
        return ""

    async def astream_complete(self, prompt, **kwargs):
        pass


class MockEmbedding(BaseEmbedding):
    """Mock Embedding that conforms to the BaseEmbedding interface."""

    def _get_query_embedding(self, query: str) -> list[float]:
        return [1.0] * 10

    def _get_text_embedding(self, text: str) -> list[float]:
        return [1.0] * 10

    async def _aget_query_embedding(self, query: str) -> list[float]:
        return self._get_query_embedding(query)

    async def _aget_text_embedding(self, text: str) -> list[float]:
        return self._get_text_embedding(text)


def pytest_configure(config):
    """Start mock before test collection."""
    patcher_llm = patch(
        "llama_index.llms.google_genai.GoogleGenAI", return_value=MockLLM()
    )
    patcher_embedding = patch(
        "llama_index.embeddings.google_genai.GoogleGenAIEmbedding",
        return_value=MockEmbedding(),
    )

    config.patcher_llm = patcher_llm
    config.patcher_embedding = patcher_embedding
    config.patcher_llm.start()
    config.patcher_embedding.start()


def pytest_unconfigure(config):
    """Stop mock after test collection."""
    if hasattr(config, "patcher_llm"):
        config.patcher_llm.stop()
    if hasattr(config, "patcher_embedding"):
        config.patcher_embedding.stop()