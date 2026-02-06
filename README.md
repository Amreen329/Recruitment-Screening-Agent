Recruitment Screening AI Agent
📌 Overview

The Recruitment Screening AI Agent is a role-agnostic, multi-agent intelligent system that automates candidate screening by analyzing resumes and job descriptions. It compresses textual content, extracts relevant skills, performs semantic similarity matching, and generates an explainable hiring decision with a match score.

This project demonstrates how AI agents and NLP techniques can reduce recruitment time, cost, and manual effort.

🎯 Problem Statement

Manual resume screening is time-consuming, inconsistent, and costly. Recruiters often struggle to efficiently match candidates with job requirements across multiple roles.

💡 Solution

This project provides an AI-based recruitment screening system that:

Automatically parses resumes

Understands job descriptions semantically

Matches candidates based on meaning, not just keywords

Explains why a candidate is suitable or not

The system is dynamic and role-independent, meaning it works for any job position provided by the user.

🧠 AI Agent Architecture

The system follows a multi-agent pipeline, where each agent has a specific responsibility:

Resume Parser Agent
Extracts text from PDF/DOCX resumes

Text Cleaning Agent
Normalizes and preprocesses text

Compression Agent
Summarizes resume and job description to reduce processing cost

Skill Extraction Agent
Identifies technical and soft skills

Matching Agent
Uses sentence embeddings and cosine similarity for semantic matching

Explanation Agent
Generates match score, matched skills, missing skills, and final decision

🔄 Workflow

User provides a resume and job description

Resume text is extracted and cleaned

Resume and job description are compressed

Skills are extracted from both inputs

Semantic similarity score is calculated

Final hiring recommendation is generated

🛠️ Technology Stack

Language: Python

Resume Parsing: pdfplumber, python-docx

NLP & Embeddings: sentence-transformers (all-MiniLM-L6-v2)

Similarity Metric: Cosine Similarity (scikit-learn)

▶️ Installation & Execution
1️⃣ Install Dependencies
python -m pip install pdfplumber python-docx sentence-transformers scikit-learn


Or:

pip install -r requirements.txt

2️⃣ Run the Project
python main.py

📊 Sample Output
===== AI Recruitment Screening Result =====

match_score (%): 71.4
matched_skills: ['python', 'data analysis', 'machine learning', 'sql']
missing_skills: []
final_decision: Partial Match

✅ Key Features

Role-agnostic design (supports any job position)

Multi-agent AI architecture

Semantic (meaning-based) matching

Explainable AI decisions

Lightweight and cost-efficient

GitHub-ready and reproducible

🚀 Applications

Recruitment & HR automation

Resume shortlisting systems

Talent acquisition platforms

AI agent demonstrations

📌 Conclusion

This project demonstrates how multiple AI agents can collaboratively solve a real-world recruitment problem. By combining NLP, semantic embeddings, and explainable decision logic, the system provides an efficient and scalable candidate screening solution.
