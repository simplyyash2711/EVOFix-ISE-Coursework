import os
from openai import OpenAI

def generate_patch(prompt):
    # Initialize the client. It automatically picks up the OPENAI_API_KEY environment variable.
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"[LLM Error] Failed to generate patch: {e}")
        return ""
