import os

from dotenv import load_dotenv
from google import genai

load_dotenv()


def local_fallback_recommendation(priority: str = "low") -> str:
    if priority == "high":
        return (
            "Traiter ce sujet en priorité : reproduire le problème, identifier la cause, "
            "corriger rapidement puis vérifier que la production est stable."
        )

    if priority == "medium":
        return (
            "Clarifier le besoin, découper le problème en petites actions, "
            "puis livrer une première amélioration testable."
        )

    return (
        "Commencer par une version simple qui répond au besoin principal, "
        "puis itérer avec les retours utilisateur."
    )


def call_llm(prompt: str, priority: str = "low") -> str:
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return local_fallback_recommendation(priority)

    models = [
        os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        "gemini-2.0-flash",
        "gemini-2.0-flash-lite",
    ]

    client = genai.Client(api_key=api_key)

    for model in models:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
            )

            if response.text:
                return response.text

        except Exception:
            continue

    return local_fallback_recommendation(priority)