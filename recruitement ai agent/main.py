# --------- Imports ----------
import pdfplumber
import docx
import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# --------- Agent 1: Resume Parser Agent ----------
def resume_parser_agent(file_path):
    text = ""

    if file_path.endswith(".pdf"):
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        for para in doc.paragraphs:
            text += para.text + "\n"

    print("Resume text length:", len(text))  

    return text


# --------- Agent 2: Text Cleaning Agent ----------
def clean_text_agent(text):
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-zA-Z0-9,. ]', '', text)
    return text.strip()


# --------- Agent 3: Compression (Summarization) Agent ----------
def compression_agent(text, max_words=150):
    words = text.split()
    return " ".join(words[:max_words])


# --------- Agent 4: Skill Extraction Agent ----------
SKILL_LIST = [
    "python", "java", "sql", "machine learning", "deep learning",
    "data analysis", "nlp", "excel", "communication", "leadership",
    "tensorflow", "pytorch", "aws", "docker"
]

def skill_extraction_agent(text):
    text = text.lower()
    skills_found = []

    for skill in SKILL_LIST:
        if skill in text:
            skills_found.append(skill)

    return list(set(skills_found))


# --------- Agent 5: Matching Agent (Embeddings) ----------
model = SentenceTransformer("all-MiniLM-L6-v2")

def matching_agent(resume_text, jd_text):
    embeddings = model.encode([resume_text, jd_text])
    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return round(similarity * 100, 2)


# --------- Agent 6: Explanation Agent ----------
def explanation_agent(match_score, resume_skills, jd_skills):
    matched_skills = list(set(resume_skills) & set(jd_skills))
    missing_skills = list(set(jd_skills) - set(resume_skills))

    if match_score >= 75:
        decision = "Strong Match"
    elif match_score >= 50:
        decision = "Partial Match"
    else:
        decision = "Not Suitable"

    return {
        "match_score (%)": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "final_decision": decision
    }


# --------- MAIN AI AGENT CONTROLLER ----------
def recruitment_screening_ai_agent(resume_path, job_description):

    # Resume Parsing
    resume_text = resume_parser_agent(resume_path)
    resume_text = clean_text_agent(resume_text)

    # JD Cleaning
    jd_text = clean_text_agent(job_description)

    # Compression
    resume_summary = compression_agent(resume_text)
    jd_summary = compression_agent(jd_text)

    # Skill Extraction
    resume_skills = skill_extraction_agent(resume_summary)
    jd_skills = skill_extraction_agent(jd_summary)

    # Matching
    match_score = matching_agent(resume_summary, jd_summary)

    # Explanation
    result = explanation_agent(match_score, resume_skills, jd_skills)

    return result


# --------- RUN THE AGENT ----------
if __name__ == "__main__":

    print("AI Agent started...")

    job_description = """
    Looking for a Python developer with experience in Machine Learning,
    Data Analysis, SQL, and good communication skills.
    """

    resume_file = "resume.pdf"

    output = recruitment_screening_ai_agent(resume_file, job_description)

    print("\n===== AI Recruitment Screening Result =====\n")
    for key, value in output.items():
        print(f"{key}: {value}")

    print("\nAI Agent finished execution.")
