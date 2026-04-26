"""
antigravity_openrouter_bridge.py
Skrypt ułatwiający połączenie Google Antigravity IDE z OpenRouter.
Umożliwia wybór najnowszych modeli: Claude Opus 4.6, Qwen3.6 Plus, Gemma 4.
"""
import os
import sys
from openai import OpenAI
from typing import Optional

# Mapowanie łatwych nazw na dokładne ID modeli w OpenRouter
SUPPORTED_MODELS = {
    "opus": "anthropic/claude-4.6-opus-20260205",  # Claude Opus 4.6
    "qwen": "qwen/qwen3.6-plus-preview",          # Qwen3.6 Plus
    "gemma": "google/gemma-4-9b-it"               # Gemma 4
}

class AntigravityOpenRouterBridge:
    def __init__(self, api_key: Optional[str] = None):
        # Pobranie klucza z parametru lub zmiennej środowiskowej
        self.api_key = api_key or os.environ.get("OPENROUTER_API_KEY")

        if not self.api_key:
            raise ValueError("Brak klucza API! Ustaw zmienną OPENROUTER_API_KEY.")

        # Inicjalizacja klienta w standardzie OpenAI skierowanego na OpenRouter
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=self.api_key,
            default_headers={
                "HTTP-Referer": "https://github.com/gacek78/antigravity-openrouter-bridge",
                "X-Title": "Antigravity Agent Panel"
            }
        )

    def generate_response(self, prompt: str, model_alias: str = "qwen") -> str:
        """Wysyła zapytanie do wybranego modelu przez OpenRouter."""
        model_id = SUPPORTED_MODELS.get(model_alias.lower())

        if not model_id:
            available = ", ".join(SUPPORTED_MODELS.keys())
            raise ValueError(f"Nieznany model: {model_alias}. Dostępne: {available}")

        print(f"🔄 Łączenie z modelem {model_id} przez OpenRouter...")

        try:
            response = self.client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are an expert coding assistant integrated into the Antigravity IDE agent panel."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"❌ Błąd połączenia: {str(e)}"

    def list_models(self) -> None:
        """Wyświetla dostępne modele i ich ID."""
        print("\n📋 Dostępne modele:")
        for alias, model_id in SUPPORTED_MODELS.items():
            print(f"  {alias:8} → {model_id}")


# Sekcja testowa
if __name__ == "__main__":
    bridge = AntigravityOpenRouterBridge()

    if "--list" in sys.argv:
        bridge.list_models()
        sys.exit(0)

    # Domyślny test dla Qwen 3.6 Plus
    test_model = sys.argv[1] if len(sys.argv) > 1 else "qwen"
    test_prompt = sys.argv[2] if len(sys.argv) > 2 else "Napisz krótką funkcję w Pythonie odwracającą string."

    wynik = bridge.generate_response(test_prompt, test_model)
    print("\n--- Otrzymana odpowiedź ---")
    print(wynik)
