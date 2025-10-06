from llama_index.core import Settings
# from llama_index.embeddings.openai import OpenAIEmbedding
# from llama_index.llms.openai import OpenAI
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from dotenv import load_dotenv
import os

load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
llm = GoogleGenAI(model="gemini-2.5-flash")
Settings.llm = llm
Settings.embed_model = GoogleGenAIEmbedding()

# llm = OpenAI(model="gpt-4o")
# Settings.llm = llm
# Settings.embed_model = OpenAIEmbedding()
