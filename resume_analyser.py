import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv
import PyPDF2

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Resume analyzer", layout="wide")

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_desc = st.text_area("Paste Job Description", height=200)

def extract_text(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def build_prompt(resume, job):
    prompt = f"""
    Compare the following resume with the job description.

    Resume:
    {resume}

    Job Description:
    {job}

    Provide:
    1. Match Score (percentage)
    2. Missing Skills
    3. Improvement Suggestions
    4. Improved Resume Bullet Points
    """
    return prompt

if st.button("Analyze"):
    if uploaded_file is None or job_desc.strip() == "":
        st.warning("Upload resume and enter job description")
    else:
        resume_text = extract_text(uploaded_file)
        prompt = build_prompt(resume_text, job_desc)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4
        )

        result = response.choices[0].message.content

        st.subheader("Analysis Result")
        st.write(result)