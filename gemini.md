Project: PDF Summarizer & Quiz Generator (Streamlit + Gemini 2.5 Flash)

This project builds a PDF Summarizer and Quiz Generator using:

- **Python**
- **Streamlit UI**
- **Google Gemini 2.5 Flash (OpenAI-compatible API)**
- **OpenAgents SDK (Agent, Runner, Tools)**
- **pypdf** for PDF text extraction
- **python-dotenv** for environment variables

---

# 🔐 Environment Requirements
use .env file in thsi project folder for the GEMINI_API_KEY already inside it

No other environment variables are needed.

---

# 📦 Python Dependencies 

The project MUST install these:

streamlit
openai
pypdf
python-dotenv
openai-agents

Also ensure pydantic exists:


# 🤖 Model Configuration (MANDATORY RULES — DO NOT CHANGE)

The agent MUST always be created using:

```python
gemini_model_config = {
    "api_key": GEMINI_API_KEY,
    "model": "gemini-2.5-flash",
    "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/"
}
Rules the model must follow:

Never use any LiteLLM URL

Never use api.litellm.ai

Never use gemini-pro

Never use GPT models

Only use "gemini-2.5-flash"

Only use the Google OpenAI-compatible endpoint above

When creating the model:

model = OpenAIChatCompletionsModel(**gemini_model_config)
🛠 Agent Implementation Requirements
The agent must follow this structure:

Use Agent, Runner,OpenAIChatCompletionsModel and function_tool from openai-agents

Load API key from .env

Use AsyncOpenAI with the config above

Provide instructions:
“You are a Study Notes Assistant. First produce a concise summary in bullets, then generate a multiple-choice quiz.”

The agent MUST expose one tool:

@function_tool
def extract_pdf_text(file_path: str) -> str:
📄 PDF Text Extraction Requirements
Use pypdf:

from pypdf import PdfReader
The function to read uploaded PDFs:

def get_pdf_text(pdf_docs):
    
🖥 Streamlit UI Requirements
Layout:

Sidebar: PDF uploader

Two columns:

Left: Summary generator

Right: Quiz generator

Buttons:

"Generate Summary"

"Generate Quiz"

Never guess model names. Only use gemini-2.5-flash.

Never alter the base_url.

Never use LiteLLM.

Do not modify the Python architecture unless user explicitly asks.

Do not generate alternative models or endpoints.

Run commands only when the user approves.

✔ Expected Output
A working Streamlit application that:

Uploads PDF

Extracts text

Generates summary

Generates quiz

Displays everything cleanly