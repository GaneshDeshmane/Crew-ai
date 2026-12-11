"""One OpenAI-compatible client; each role can use a different model."""
import json
import os
import re

import httpx


class LLMError(RuntimeError):
    pass


class LLM:
    async def chat(self, role: str, messages: list[dict]) -> str:
        key = os.getenv("LLM_API_KEY")
        if not key:
            raise LLMError("LLM_API_KEY is not set. Copy .env.example to .env and add your key.")
        base = os.getenv("LLM_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
        model = os.getenv(f"MODEL_{role.upper()}", "openrouter/auto")
        async with httpx.AsyncClient(timeout=120) as client:
            r = await client.post(f"{base}/chat/completions",
                                  headers={"Authorization": f"Bearer {key}"},
                                  json={"model": model, "messages": messages})
        if r.status_code != 200:
            raise LLMError(f"{model}: HTTP {r.status_code} {r.text[:300]}")
        try:
            return r.json()["choices"][0]["message"]["content"] or ""
        except (KeyError, IndexError, ValueError) as e:
            raise LLMError(f"{model}: unexpected response {r.text[:300]}") from e


def parse_json(text: str) -> dict | None:
    """Models often wrap JSON in prose or code fences; pull out the first object."""
    decoder = json.JSONDecoder()
    for match in re.finditer(r"\{", text):
        try:
            obj, _ = decoder.raw_decode(text[match.start():])
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict):
            return obj
    return None
