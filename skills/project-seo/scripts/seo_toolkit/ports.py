"""Ports: what the application needs from the outside world. Adapters in `adapters/` implement them."""
from typing import Protocol


class NotConfigured(Exception):
    """A data source has no credentials. Callers report its metrics as unavailable, never as numbers."""


class SourceError(Exception):
    """A data source answered with an error after retries."""


class PageSource(Protocol):
    def crawl(self, start_url: str, max_pages: int) -> dict:
        """Returns {"pages": [page dict], "robots": {...}, "sitemaps": [...]}."""


class Store(Protocol):
    def save_report(self, envelope: dict) -> str: ...
    def history(self, limit: int) -> list: ...
    def load_backlog(self) -> list: ...
    def save_backlog(self, items: list) -> None: ...
