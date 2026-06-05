from PyPDF2 import PdfReader
import re

resume_path = r"c:\Users\Admin\Downloads\Resume (1).pdf"
jd_path = r"C:\Users\Admin\OneDrive\Desktop\AIML\jd.txt"

def read_pdf(pdf_path):
    text = ""
    reader = PdfReader(pdf_path)

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text

def read_jd(jd_path):
    with open(jd_path, "r", encoding="utf-8") as file:
        return file.read()

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    words = text.split()
    return set(words)

def analyze_resume(resume_text, jd_text):

    resume_words = clean_text(resume_text)
    jd_words = clean_text(jd_text)
    matching_skills = resume_words.intersection(jd_words)
    missing_skills = jd_words - resume_words

    if len(jd_words) == 0:
        score = 0
    else:
        score = (len(matching_skills) / len(jd_words)) * 100

    result = {
        "matchScore": round(score, 2),
        "matchingSkills": list(matching_skills),
        "missingSkills": list(missing_skills),
        "summary": f"Candidate matches {round(score, 2)}% of job requirements."
    }

    return result

resume_text = read_pdf(resume_path)
jd_text = read_jd(jd_path)
result = analyze_resume(resume_text, jd_text)

print("Resume Match Result:\n")
print(result)