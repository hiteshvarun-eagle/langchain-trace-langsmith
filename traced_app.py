
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Load API keys from .env
load_dotenv()

# 1. Initialize the AI model
llm = ChatOpenAI(model="gpt-4o-mini")

# 2. Create three questions
prompts = [
    "Explain artificial intelligence in simple words with three examples.",
    "Write a Python program to calculate factorial of a number.",
    "Explain how Retrieval-Augmented Generation (RAG) works."
]

# 3. Send questions and print responses
for i, prompt in enumerate(prompts, start=1):

    print("\n" + "=" * 60)
    print(f"PROMPT {i}")
    print("=" * 60)

    print("Question:", prompt)

    response = llm.invoke(prompt)

    print("\nAI RESPONSE:")
    print(response.content)

    print("\n" + "=" * 60)
