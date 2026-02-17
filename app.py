
"""
Main application file for running the LLM Chain example
"""

import os
from dotenv import load_dotenv
from utils.llm_chain import create_chain

load_dotenv()

def main():
    chain = create_chain()

    concept = input("Enter a concept to explain: ")

    response = chain.invoke({
        "concept": concept
    })

    print("\nResponse:\n")
    print(response.content)


if __name__ == "__main__":
    main()
