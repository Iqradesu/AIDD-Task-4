import streamlit as st
import pypdf
import os
import io
import asyncio
import nest_asyncio
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel

nest_asyncio.apply()
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    st.error("GEMINI_API_KEY not found in environment variables. Please set it in your .env file.")
    st.stop()

# --- PDF Text Extraction ---
def get_pdf_text(pdf_docs):
    text = ""
    for pdf_doc in pdf_docs:
        reader = pypdf.PdfReader(io.BytesIO(pdf_doc.read()))
        for page in reader.pages:
            text += page.extract_text() or ""
    return text

# --- Model & Agent Setup ---
external_client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

study_notes_assistant = Agent(
    name="StudyNotesAssistant",
    instructions="You are a Study Notes Assistant. First produce a concise summary in bullets, then generate a multiple-choice quiz from the text provided.",
    model=model,
    tools=[]
)

# --- Async PDF Processing ---
async def process_pdf_with_agent_async(pdf_text_content: str):
    prompt = f"Summarize this text in bullets and create a 5-question multiple-choice quiz with 4 options each:\n\n{pdf_text_content}"
    result = await Runner.run(study_notes_assistant, prompt)
    return getattr(result, "final_output", str(result))

def process_pdf_with_agent(pdf_text_content: str):
    return asyncio.run(process_pdf_with_agent_async(pdf_text_content))

# --- Streamlit UI ---
st.set_page_config(layout="wide")
st.title("Study Notes Summarizer & Quiz Generator")

with st.sidebar:
    st.header("Upload your PDF")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])

pdf_text = ""
if uploaded_file:
    st.success("File uploaded successfully!")
    with st.spinner("Extracting text from PDF..."):
        pdf_text = get_pdf_text([uploaded_file])

if pdf_text:
    st.subheader("Extracted Text Preview:")
    st.text_area("Original PDF Content", pdf_text[:2000] + "...", height=300)

    if st.button("Generate Summary and Quiz"):
        with st.spinner("Generating summary and quiz..."):
            agent_output = process_pdf_with_agent(pdf_text)

            # --- CLEAN & RELIABLE SPLITTING ---
            output_lower = agent_output.lower()

            summary_markers = ["summary:", "summaries:", "bullet summary:", "key points:"]
            quiz_markers = ["quiz:", "mcqs:", "multiple-choice", "questions:"]

            summary_idx = None
            quiz_idx = None

            # Find summary start
            for marker in summary_markers:
                i = output_lower.find(marker)
                if i != -1:
                    summary_idx = i + len(marker)
                    break

            # Find quiz start
            for marker in quiz_markers:
                i = output_lower.find(marker)
                if i != -1:
                    quiz_idx = i
                    break

            if summary_idx is not None and quiz_idx is not None:
                summary_content = agent_output[summary_idx:quiz_idx].strip()
                quiz_content = agent_output[quiz_idx:].strip()
            else:
                summary_content = agent_output
                quiz_content = "No quiz detected."

            # --- Display clean vertical layout ---
            st.subheader("📌 Summary")
            st.markdown(summary_content if summary_content else "No summary generated.")
