"""What every LLM judge behind an HTTP API shares: the DRY prompt in, one JSON verdict out, a few pairs at once."""

import os
from concurrent.futures import ThreadPoolExecutor

import httpx

from dry_lint.judges.command import PROMPT_VERSION, parse_verdict, prompt
from dry_lint.models import Candidate, Verdict
from dry_lint.settings import Settings


def provider_failure(provider: str, error: Exception) -> str:
    """
    Why a provider refused a request: the error's type, its HTTP status and the provider's own message, from the
    error body the SDK parsed. An adopter restores a judge from this (a revoked key, no credit, a retired model).
    The request, which holds source, is never part of it.
    """
    body = getattr(error, "body", None)
    inner = body.get("error") if isinstance(body, dict) else None
    message = inner.get("message") if isinstance(inner, dict) else None
    status = getattr(error, "status_code", None)
    parts = [type(error).__name__, f"HTTP {status}" if status else "", " ".join(str(message or "").split())[:120]]
    return f"{provider} request failed: " + ", ".join(part for part in parts if part)


class HttpJudge:
    """A judge is `name`, its API key's environment variable, and how to ask and read one answer."""

    strict_version = True
    name = ""
    key_variable = ""
    default_model = ""

    def __init__(
        self,
        model: str = "",
        api_key: str | None = None,
        workers: int = 4,
        timeout: float = 120,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.api_key = api_key or os.environ.get(self.key_variable, "")
        if not self.api_key:
            raise ValueError(f"The {self.name} judge needs {self.key_variable}")
        self.model = model or self.default_model
        self.workers, self.timeout, self.transport = workers, timeout, transport
        self.version = f"{PROMPT_VERSION}:{self.model}"

    def request(self, text: str) -> tuple[str, dict, dict]:
        """The URL, headers and JSON body that ask the model `text`."""
        raise NotImplementedError

    def answer(self, body: dict) -> str:
        """The model's text, from the response body."""
        raise NotImplementedError

    def _ask(self, client: httpx.Client, candidate: Candidate) -> Verdict:
        url, headers, body = self.request(prompt(candidate))
        response = client.post(url, json=body, headers=headers)
        response.raise_for_status()
        return parse_verdict(self.answer(response.json()), self.name, self.version)

    def judge(self, candidates: list[Candidate], settings: Settings) -> list[Verdict]:
        with (
            httpx.Client(timeout=self.timeout, transport=self.transport) as client,
            ThreadPoolExecutor(self.workers) as pool,
        ):
            return list(pool.map(lambda c: self._ask(client, c), candidates))
