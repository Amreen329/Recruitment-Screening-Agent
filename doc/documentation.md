Project Documentation
Recruitment Screening AI Agent
1. Introduction

Recruitment is a critical process in organizations, but manual resume screening is time-consuming, inconsistent, and prone to human bias. With the increasing number of job applications, recruiters require intelligent systems that can automatically analyze resumes and match candidates to job requirements efficiently.

The Recruitment Screening AI Agent is designed to address this problem by using Artificial Intelligence and Natural Language Processing (NLP) techniques to automate candidate screening in an explainable and scalable manner.

2. Problem Statement

Manual resume screening involves:

High time consumption

Inconsistent evaluation

Difficulty in matching skills across different resumes

Increased operational cost

Recruiters often rely on keyword-based filtering, which fails to capture the semantic meaning of resumes and job descriptions.

3. Proposed Solution

This project proposes a multi-agent AI-based recruitment screening system that:

Automatically parses resumes

Understands job descriptions semantically

Matches candidates based on meaning, not just keywords

Provides an explainable hiring decision

The system is role-agnostic, meaning it can adapt to any job role provided dynamically by the user.

4. System Architecture

The system follows a multi-agent architecture, where each agent performs a specific task:

4.1 Resume Parser Agent

Extracts text from resumes (PDF/DOCX)

Converts unstructured files into machine-readable text

4.2 Text Cleaning Agent

Removes unnecessary symbols and extra spaces

Normalizes the extracted text

4.3 Compression Agent

Summarizes resumes and job descriptions

Reduces processing cost and improves efficiency

4.4 Skill Extraction Agent

Identifies technical and soft skills

Uses predefined skill lists and NLP techniques

4.5 Matching Agent

Converts text into embeddings using a transformer model

Calculates semantic similarity using cosine similarity

4.6 Explanation Agent

Generates match score

Identifies matched and missing skills

Produces final hiring recommendation

5. Workflow

User provides a resume and job description

Resume text is extracted and cleaned

Resume and job description are compressed

Skills are extracted from both inputs

Semantic similarity score is computed

Final decision is generated with explanation

6. Technology Stack
Component	Technology
Programming Language	Python
Resume Parsing	pdfplumber, python-docx
NLP & Embeddings	sentence-transformers (all-MiniLM-L6-v2)
Similarity Metric	Cosine Similarity
Development Environment	VS Code
7. Implementation Details

Sentence embeddings are generated using MiniLM transformer model

Semantic similarity is calculated using cosine similarity

Decision thresholds:

≥ 75% → Strong Match

50%–74% → Partial Match

< 50% → Not Suitable

8. Sample Output
===== AI Recruitment Screening Result =====

match_score (%): 71.4
matched_skills: ['python', 'data analysis', 'machine learning', 'sql']
missing_skills: []
final_decision: Partial Match

9. Key Features

Role-independent and reusable design

Multi-agent AI pipeline

Semantic matching instead of keyword matching

Explainable AI decisions

Lightweight and cost-efficient

10. Applications

Recruitment and HR automation

Resume shortlisting systems

Talent acquisition platforms

AI agent demonstrations and academic projects

11. Limitations

Does not support OCR for scanned resumes

Processes one resume at a time

Skill extraction depends on predefined skill list

12. Future Enhancements

OCR integration for scanned PDFs

Streamlit-based web interface

Batch processing of multiple resumes

Integration with Applicant Tracking Systems (ATS)

13. Conclusion

The Recruitment Screening AI Agent demonstrates how multiple AI agents can collaborate to solve real-world recruitment challenges. By combining NLP, semantic embeddings, and explainable decision logic, the system provides an efficient, scalable, and transparent solution for candidate screening.