import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class LLMService:
    """
    Groq LLM Service
    """

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env file")

        self.client = Groq(api_key=api_key)

    def generate(
        self,
        question: str,
        context: str,
        history: list = None,
    ) -> str:

        if history is None:
            history = []

        messages = [
            {
                "role": "system",
                "content": """
You are an Enterprise AI Search assistant.

Always answer ONLY using the provided context.

The conversation history is provided to understand references like:
- it
- this
- that
- he
- she
- they

If the answer is not contained in the context, reply exactly:

I couldn't find that information in the uploaded documents.
"""
            }
        ]

        # Conversation history
        messages.extend(history)

        # Current question + retrieved context
        messages.append(
            {
                "role": "user",
                "content": f"""
Context:
{context}

Question:
{question}
"""
            }
        )

        try:

            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                temperature=0,
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            return f"Groq Error: {str(e)}"