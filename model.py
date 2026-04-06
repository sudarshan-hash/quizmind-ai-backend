from groq import Groq
import os


client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)

def modelRes(subject: str, mcqNumber: int=10):
    prompt = f''' You are an MCQ generator. Generate {mcqNumber} multiple-choice questions based on the subject: ${subject}.'''
    instructions=''' Rules:
- Each question must have 4 options
- Only one option should be correct
- Use double quotes on all keys
- No trailing commas
- No markdown
- No explanation
- Follow this schema:
- Output must be ONLY a JavaScript array in this structure:

[
  {
    "question": "string",
    "options": ["string","string","string","string"],
    "ans": "string"
  }
]

IMPORTANT:
- Do NOT include "const MCQ"
- Do NOT include type definitions
- Do NOT include explanations or extra text
- Return only the array starting with [ and ending with ]'''
    
    response = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt + instructions
            }
        ],
        model="openai/gpt-oss-safeguard-20b"
    )
    return response
