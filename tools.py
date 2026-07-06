from langchain.tools import tool
from langchain_ollama import OllamaLLM
import os

# Load the local Ollama model
llm = OllamaLLM(model="qwen2.5:3b")


@tool
def search_local_docs(query: str) -> str:
    """
    Search local markdown documents.

    Use this tool whenever the user asks about
    Agents, RAG, transformers, embeddings,
    machine learning, or any technical topic.
    """

    docs_path = "docs"

    if not os.path.exists(docs_path):
        return "The docs folder does not exist."

    results = []

    query_words = query.lower().split()

    for file in os.listdir(docs_path):

        if file.endswith(".md"):

            with open(
                os.path.join(docs_path, file),
                "r",
                encoding="utf-8"
            ) as f:

                content = f.read()

                matches = sum(
                    word in content.lower()
                    for word in query_words
                )

                if matches > 0:

                    results.append(
                        f"FILE: {file}\n\n{content}"
                    )

    if results:
        return "\n\n".join(results)

    return "No matching documents found."


@tool
def summarize(text: str) -> str:
    """
    Summarize long technical text.
    """

    prompt = f"""
You are an expert technical writer.

Summarize the following text into clear bullet points.

TEXT:
{text}
"""

    return llm.invoke(prompt)





@tool
def count_words(text: str) -> str:
    """
    Count the number of words in a piece of text.
    Useful for checking document size.
    """

    words = len(text.split())

    return f"The text contains {words} words."