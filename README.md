# AI-Resume-Analyzer


## Project Overview

This project is a web-based resume analyzer that evaluates resumes based on a given job description.
It uses AI to analyze the content of a resume and provides insights such as relevance, strengths, and areas for improvement.

---

## Tech Stack

* Python
* Streamlit
* Groq API
* python-dotenv

---

## Problem Statement

The project helps job seekers understand how well their resume matches a job description.
It simplifies the resume screening process by highlighting missing skills, key strengths, and improvement areas, making it useful for both candidates and recruiters.

---

## How to Run

### Clone the repository

```bash id="h8x2qp"
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### Install dependencies

```bash id="3f6nka"
pip install -r requirements.txt
```

### Set up environment variables

Create a `.env` file in the root directory and add:

```bash id="q7r1lu"
GROQ_API_KEY=your_api_key_here
```

### Run the application

```bash id="m2b8zs"
streamlit run app.py
```

The application will open in your browser.
