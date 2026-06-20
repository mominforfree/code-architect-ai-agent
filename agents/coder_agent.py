import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()
MODEL_NAME = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


def clean_code(code: str) -> str:
    code = code.strip()

    if code.startswith("```python"):
        code = code.replace("```python", "", 1).strip()

    if code.startswith("```"):
        code = code.replace("```", "", 1).strip()

    if code.endswith("```"):
        code = code[:-3].strip()

    return code


def generate_code(requirements: str, previous_code: str = "", previous_error: str = "") -> str:
    system_prompt = """
You are the Coder Agent in a multi-agent coding system.

Your job:
- Write clean, working Python code.
- Return ONLY raw Python code.
- Do not use markdown.
- Do not explain anything.
- Code should be beginner-friendly and readable.
- Add comments where helpful.

Very important rules:
- Do NOT use input().
- Do NOT use plt.show().
- Do NOT create infinite loops.
- Use fixed sample values inside the script.
- If plotting is needed, save the plot as workspace/output.png.
- Make sure folders exist before saving files.
- Make sure the code can run as a normal Python script without user interaction.
"""

    user_message = f"""
Requirements:
{requirements}

Previous Code:
{previous_code}

Previous Error:
{previous_error}

Now write the corrected final Python code.
"""

    response = client.responses.create(
        model=MODEL_NAME,
        input=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ]
    )

    return clean_code(response.output_text)