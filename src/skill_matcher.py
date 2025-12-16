from typing import Dict, List, Set
from .preprocess import normalize

DEFAULT_SKILLS = [
    "python", "sql", "postgresql", "mysql",
    "machine learning", "ml", "deep learning",
    "nlp", "spacy", "nltk",
    "scikit-learn", "sklearn",
    "data preprocessing", "feature extraction",
    "computer vision", "opencv",
    "flask", "rest", "api",
    "git", "docker", "kubernetes"
]

# aynı skill'in farklı yazımları
SYNONYMS = {
    "ml": "machine learning",
    "sklearn": "scikit-learn",
}

def _apply_synonyms(found: Set[str]) -> Set[str]:
    normalized = set()
    for s in found:
        normalized.add(SYNONYMS.get(s, s))
    return normalized

def extract_skills(text: str, skills: List[str] = DEFAULT_SKILLS) -> Set[str]:
    t = normalize(text)
    found = set()
    for s in skills:
        if s in t:
            found.add(s)
    return _apply_synonyms(found)

def compare_skills(cv_text: str, job_text: str, skills: List[str] = DEFAULT_SKILLS) -> Dict[str, List[str]]:
    cv = extract_skills(cv_text, skills)
    job = extract_skills(job_text, skills)

    matched = sorted(cv.intersection(job))
    missing = sorted(job.difference(cv))
    extra = sorted(cv.difference(job))

    return {"matched": matched, "missing": missing, "extra": extra}
