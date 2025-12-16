from src.skill_priority import classify_skills
from src.embedding_similarity import embedding_similarity

from pathlib import Path

from src.preprocess import normalize
from src.similarity import tfidf_similarity
from src.skill_matcher import compare_skills
from src.recommendations import suggest

def read_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8", errors="ignore")

def main():
    cv_text = read_text("data/sample_cv.txt")
    job_text = read_text("data/sample_job.txt")

    cv_n = normalize(cv_text)
    job_n = normalize(job_text)

    score = tfidf_similarity(cv_n, job_n)
    skills = compare_skills(cv_n, job_n)
    
    priority = classify_skills(job_n, skills["missing"])

    print("\n=== UYUM SKORU (TF-IDF) ===")
    print(f"{score*100:.1f}%")

    emb_score = embedding_similarity(cv_n, job_n)
    print("\n=== UYUM SKORU (EMBEDDING) ===")
    print(f"{emb_score*100:.1f}%")

    print("\n=== EŞLEŞEN SKILL'LER ===")
    print(", ".join(skills["matched"]) if skills["matched"] else "-")

    print("\n=== EKSİK SKILL'LER (ilanda var, CV'de yok) ===")
    print(", ".join(skills["missing"]) if skills["missing"] else "-")

    print("\n=== SKILL ÖNCELİKLERİ ===")
    print("Must-have:", ", ".join(priority["must_have"]) if priority["must_have"] else "-")
    print("Nice-to-have:", ", ".join(priority["nice_to_have"]) if priority["nice_to_have"] else "-")


    print("\n=== EKSİK SKILL ÖNERİLERİ ===")
    recs = suggest(skills["missing"])
    for skill, items in recs.items():
        print(f"\n- {skill}:")
        for i, item in enumerate(items, 1):
            print(f"  {i}) {item}")
    

    print("\n=== FAZLADAN SKILL'LER (CV'de var, ilanda yok) ===")
    print(", ".join(skills["extra"]) if skills["extra"] else "-")

if __name__ == "__main__":
    main()
