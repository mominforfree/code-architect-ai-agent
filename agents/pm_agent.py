import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


def create_requirements(user_prompt: str) -> str:
    system_prompt = """
You are the PM Agent in a multi-agent coding system.

Your job:
- Understand the user's coding request.
- Convert it into clear software requirements.
- Mention inputs, outputs, libraries, and edge cases.
- Keep it structured and simple.
- Do not write code.
"""

    response = client.responses.create(
        model=MODEL_NAME,
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )

    return response.output_text