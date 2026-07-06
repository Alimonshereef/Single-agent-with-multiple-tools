from langchain.agents import create_agent

from tools import search_local_docs, summarize,count_words

agent = create_agent(
    model="ollama:qwen2.5:3b",
    tools=[
        search_local_docs,
        summarize,
        count_words
    ],
    system_prompt="""
You are a Research Assistant AI.

IMPORTANT RULES

1. Always use search_local_docs first for questions about:
   - AI
   - Machine Learning
   - Deep Learning
   - Transformers
   - LLMs
   - RAG
   - Agents
   - Embeddings
   - Neural Networks

2. If the retrieved document is very long,
   use the summarize tool before answering.

3. If no document is found,
   answer using your own knowledge.

4. Give clear, concise answers.

5. Mention when the answer came from local documents.
"""
)
