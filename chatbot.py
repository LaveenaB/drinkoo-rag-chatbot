"""OpenRouter API client for DRINKOO chatbot LLM inference."""
import logging
from typing import List, Dict

import requests

from app.config import settings

logger = logging.getLogger(__name__)


class OpenRouterClient:
    """Thin wrapper around the OpenRouter chat-completions API."""

    def __init__(self) -> None:
        self.api_key  = settings.openrouter_api_key
        self.model    = settings.openrouter_model
        self.base_url = settings.openrouter_base_url.rstrip("/")

    def chat(
        self,
        system_prompt: str,
        messages: List[Dict[str, str]],
        max_tokens: int = 512,
    ) -> str:
        """Send a chat request to OpenRouter. Returns the assistant reply text."""
        if not self.api_key:
            logger.warning("OPENROUTER_API_KEY not set – using fallback response")
            return self._fallback(messages)

        payload = {
            "model": self.model,
            "messages": [{"role": "system", "content": system_prompt}] + messages,
            "max_tokens": max_tokens,
            "temperature": 0.3,
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://drinkoo.example.com",
            "X-Title": "DRINKOO RAG Chatbot",
        }
        try:
            resp = requests.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                headers=headers,
                timeout=30,
            )
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"].strip()
        except requests.exceptions.Timeout:
            logger.error("OpenRouter request timed out")
            return "The DRINKOO assistant is temporarily unavailable. Please try again."
        except requests.exceptions.RequestException as exc:
            logger.error("OpenRouter request failed: %s", exc)
            return "The DRINKOO assistant encountered an error. Please try again later."

    @staticmethod
    def _fallback(messages: List[Dict[str, str]]) -> str:
        last = messages[-1]["content"] if messages else ""
        return (
            f"I received your message: '{last[:80]}'. "
            "OpenRouter API key is not configured. Please set OPENROUTER_API_KEY."
        )
