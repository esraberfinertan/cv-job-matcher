from typing import Dict, List

RECOMMENDATIONS = {
    "flask": [
        "Basit bir Flask uygulaması yap: 2 textarea (CV + Job) + 'Analiz Et' butonu.",
        "REST endpoint ekle: /analyze (POST) -> skor ve skill gap döndür.",
    ],
    "api": [
        "REST API temelleri: GET/POST, status code, JSON response.",
        "Postman ile test et ve README'ye örnek request/response koy.",
    ],
    "docker": [
        "Projeyi Dockerfile ile containerize et.",
        "README'ye 'docker build' ve 'docker run' komutlarını ekle.",
    ],
}

def suggest(missing_skills: List[str]) -> Dict[str, List[str]]:
    out = {}
    for s in missing_skills:
        key = s.lower()
        if key in RECOMMENDATIONS:
            out[s] = RECOMMENDATIONS[key]
        else:
            out[s] = ["Bu skill için 1 küçük demo proje ekleyip README'ye yaz."]
    return out
