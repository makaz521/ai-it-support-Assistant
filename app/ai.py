import os

from dotenv import load_dotenv
from huggingface_hub import InferenceClient


load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

if not HF_TOKEN:
    raise ValueError("HF_TOKEN is not set in the .env file")


client = InferenceClient(
    api_key=HF_TOKEN
)


MODEL = "meta-llama/Llama-3.1-8B-Instruct"


def generate_answer(question, context):

    prompt = f"""
You are an AI IT Support Assistant.

Your job is to help users troubleshoot IT problems clearly and safely.

Use the provided IT knowledge base context to answer the user's question.

Do not invent procedures that are not supported by the context.

If the context does not contain enough information, clearly say that
the information is insufficient and recommend contacting the IT support team.

For security-sensitive actions such as account unlocking, password resets,
permissions, firewall changes, or administrator actions, remind the user
that appropriate authorization may be required.

IT KNOWLEDGE BASE:

{context}

USER QUESTION:

{question}

Provide a concise, professional IT support response.
"""


    response = client.chat_completion(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a professional enterprise IT support assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_tokens=400,
        temperature=0.2
    )

    return response.choices[0].message.content