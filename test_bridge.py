"""
test_bridge.py
Testy jednostkowe dla AntigravityOpenRouterBridge.
Uruchom: pytest test_bridge.py -v
"""
import os
import pytest
from unittest.mock import MagicMock, patch
from antigravity_openrouter_bridge import AntigravityOpenRouterBridge, SUPPORTED_MODELS


class TestBridgeInit:
    def test_raises_without_api_key(self):
        """Bez klucza API powinien rzucić ValueError."""
        with patch.dict(os.environ, {}, clear=True):
            os.environ.pop("OPENROUTER_API_KEY", None)
            with pytest.raises(ValueError, match="Brak klucza API"):
                AntigravityOpenRouterBridge(api_key=None)

    def test_accepts_explicit_api_key(self):
        """Powinien przyjąć klucz podany bezpośrednio."""
        bridge = AntigravityOpenRouterBridge(api_key="test-key")
        assert bridge.api_key == "test-key"

    def test_reads_env_variable(self):
        """Powinien odczytać klucz ze zmiennej środowiskowej."""
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "env-key"}):
            bridge = AntigravityOpenRouterBridge()
            assert bridge.api_key == "env-key"


class TestModelSelection:
    def setup_method(self):
        self.bridge = AntigravityOpenRouterBridge(api_key="test-key")

    def test_all_models_are_available(self):
        """Wszystkie trzy modele powinny być w słowniku."""
        for alias in ["opus", "qwen", "gemma"]:
            assert alias in SUPPORTED_MODELS

    def test_invalid_model_raises_error(self):
        """Nieznany alias modelu powinien rzucić ValueError."""
        with pytest.raises(ValueError, match="Nieznany model"):
            self.bridge.generate_response("test", "nieznany-model")

    @patch("antigravity_openrouter_bridge.OpenAI")
    def test_generates_response_with_correct_model(self, mock_openai):
        """Sprawdza, czy właściwy model ID jest przekazywany do API."""
        mock_client = MagicMock()
        mock_openai.return_value = mock_client
        mock_client.chat.completions.create.return_value.choices[0].message.content = "OK"

        bridge = AntigravityOpenRouterBridge(api_key="test-key")
        bridge.generate_response("prompt testowy", "opus")

        call_kwargs = mock_client.chat.completions.create.call_args[1]
        assert call_kwargs["model"] == SUPPORTED_MODELS["opus"]
