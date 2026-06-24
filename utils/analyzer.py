import re
from PyPDF2 import PdfReader

# ---------------- PDF TEXT EXTRACTION ----------------
def extract_text_from_pdf(file):
    pdf_reader = PdfReader(file)
    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + " "

    return clean_text(text)


# ---------------- CLEAN TEXT ----------------
def clean_text(text):
    if not text:
        return ""

    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    return text.lower().strip()


# ---------------- CLEAN WORDS ----------------
def clean_words(text):
    words = text.split()

    stop_words = {
        "the", "is", "and", "to", "for", "of", "in", "on",
        "a", "an", "with", "as", "by", "at", "or", "be",
        "this", "that", "it", "are", "was", "were", "from"
    }

    cleaned = {
        w for w in words
        if len(w) > 2 and w not in stop_words
    }

    return cleaned


# ---------------- ATS SCORE ----------------
def calculate_match_score(resume_text, job_description):

    resume_words = clean_words(resume_text)
    jd_words = clean_words(job_description)

    if len(jd_words) == 0:
        return 0, []

    matched = resume_words.intersection(jd_words)

    score = (len(matched) / len(jd_words)) * 100

    score = max(0, min(100, round(score)))

    return score, sorted(list(matched))