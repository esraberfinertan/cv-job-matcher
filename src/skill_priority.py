from typing import Dict, List
from .preprocess import normalize

MUST_KEYWORDS = ["requirement", "requirements", "must", "required"]
NICE_KEYWORDS = ["nice to have", "preferred", "plus"]

def classify_skills(job_text: str, skills: List[str]) -> Dict[str, List[str]]:
    job = normalize(job_text)
    must = []
    nice = []

    for s in skills:
        if s in job:
            # çevresindeki bağlama bak
            idx = job.find(s)
            window = job[max(0, idx - 50): idx + 50]

            if any(k in window for k in MUST_KEYWORDS):
                must.append(s)
            elif any(k in window for k in NICE_KEYWORDS):
                nice.append(s)
            else:
                nice.append(s)

    return {
        "must_have": sorted(set(must)),
        "nice_to_have": sorted(set(nice))
    }
