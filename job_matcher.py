import re

def clean_text(text):
    return re.sub(r'[^a-zA-Z0-9 ]', ' ', text.lower())


def match_resume(resume_text, job_description):

    resume = clean_text(resume_text)
    jd = clean_text(job_description)

    resume_words = set(resume.split())
    jd_words = set(jd.split())

    common = resume_words.intersection(jd_words)

    if len(jd_words) == 0:
        score = 0
    else:
        score = int((len(common) / len(jd_words)) * 100)

    missing = sorted(jd_words - resume_words)

    return score, missing[:25]