# 🚀 Antigravity ↔ OpenRouter Bridge

Python bridge script do łączenia **Google Antigravity IDE Agent Panel** z **OpenRouter API**.
Umożliwia wybór między trzema zaawansowanymi modelami: **Claude Opus 4.6**, **Qwen3.6 Plus** i **Gemma 4**.

## ✨ Obsługiwane modele

| Alias | Model ID | Zastosowanie |
|-------|----------|--------------|
| `opus` | `anthropic/claude-4.6-opus-20260205` | Refaktoryzacja, code review |
| `qwen` | `qwen/qwen3.6-plus-preview` | Szybkie zapytania agenta |
| `gemma` | `google/gemma-4-9b-it` | Lekkie zadania, tańszy fallback |

## 🔧 Instalacja

```bash
git clone https://github.com/gacek78/antigravity-openrouter-bridge.git
cd antigravity-openrouter-bridge
pip install -r requirements.txt
cp .env.example .env
# Uzupełnij .env swoim kluczem z openrouter.ai
```

## ⚙️ Konfiguracja

1. Pobierz klucz API z [openrouter.ai](https://openrouter.ai)
2. Wklej klucz do pliku `.env`:
   ```
   OPENROUTER_API_KEY=sk-or-v1-twój-klucz
   ```
3. Załaduj `.env` w terminalu:
   ```bash
   export $(cat .env | xargs)
   ```

## 🎯 Użycie

### Szybki test z terminala
```bash
# Test domyślny (Qwen3.6 Plus)
python antigravity_openrouter_bridge.py

# Wybierz model (opus / qwen / gemma)
python antigravity_openrouter_bridge.py opus
python antigravity_openrouter_bridge.py gemma

# Własny prompt
python antigravity_openrouter_bridge.py opus "Przejrzyj ten kod i zaproponuj refaktoryzację"

# Lista modeli
python antigravity_openrouter_bridge.py --list
```

### Użycie w kodzie
```python
from antigravity_openrouter_bridge import AntigravityOpenRouterBridge

bridge = AntigravityOpenRouterBridge()  # czyta klucz z .env / zmiennej środowiskowej
response = bridge.generate_response("Napisz test dla tej funkcji", model_alias="opus")
print(response)
```

### Integracja z Antigravity IDE
W ustawieniach panelu agenta Antigravity podaj:
- **Base URL**: `https://openrouter.ai/api/v1`
- **API Key**: twój klucz z OpenRouter
- **Model**: dowolny ID z tabeli powyżej (np. `qwen/qwen3.6-plus-preview`)

## 🧪 Testy

```bash
pytest test_bridge.py -v
```

## 🐳 Docker (opcjonalnie)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "antigravity_openrouter_bridge.py"]
```

```bash
docker build -t antigravity-bridge .
docker run -e OPENROUTER_API_KEY=$OPENROUTER_API_KEY antigravity-bridge
```
