"""
Basic LLM Chain using LangChain and OpenAI
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


def create_chain():
    """
    Creates a basic LLM chain with a prompt template.
    """

    llm = ChatOpenAI(
        model="text-embedding-3-small",
        temperature=0.7
    )

    prompt = ChatPromptTemplate.from_template(
        "Explain the following concept in simple terms:\n\n{concept}"
    )

    chain = prompt | llm

    return chain
