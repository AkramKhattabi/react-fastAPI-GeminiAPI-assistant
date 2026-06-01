from llm_service import call_llm


def detect_priority(text: str) -> str:
    urgent_words = ["urgent", "bloqué", "bloque", "erreur", "bug", "production", "crash"]
    text_lower = text.lower()

    if any(word in text_lower for word in urgent_words):
        return "high"

    if len(text) > 120:
        return "medium"

    return "low"


def extract_keywords(text: str) -> list[str]:
    words = text.split()
    cleaned_words = []

    stop_words = {
        "avec",
        "dans",
        "pour",
        "plus",
        "mais",
        "donc",
        "cela",
        "cette",
        "mon",
        "mes",
        "une",
        "des",
        "les",
        "sur",
        "qui",
        "que",
        "est",
        "j’ai",
        "j'ai",
    }

    for word in words:
        cleaned = word.strip(".,!?;:()[]{}'\"").lower()

        if len(cleaned) > 3 and cleaned not in stop_words:
            cleaned_words.append(cleaned)

    return cleaned_words[:3]


def build_llm_prompt(text: str, priority: str, keywords: list[str]) -> str:
    keywords_text = ", ".join(keywords) if keywords else "aucun mot-clé détecté"

    return f"""
Tu es un assistant IA intégré dans une mini application full-stack pour un cas pratique.

Objectif :
Analyser un message utilisateur et proposer une recommandation courte, utile et actionnable.

Message utilisateur :
{text}

Priorité détectée :
{priority}

Mots-clés détectés :
{keywords_text}

Consignes :
- Réponds en français.
- Donne une recommandation concrète.
- Maximum 2 phrases.
- Ne répète pas simplement le message utilisateur.
- Si la priorité est high, conseille de traiter le sujet rapidement.
"""


def analyze_text(text: str) -> dict:
    clean_text = text.strip()

    priority = detect_priority(clean_text)
    keywords = extract_keywords(clean_text)

    summary = (
        "Le message décrit une situation qui doit être comprise, priorisée "
        "et transformée en action concrète."
    )

    llm_prompt = build_llm_prompt(
        text=clean_text,
        priority=priority,
        keywords=keywords,
    )

    recommendation = call_llm(llm_prompt, priority)

    return {
        "summary": summary,
        "keywords": keywords,
        "recommendation": recommendation,
        "priority": priority,
    }