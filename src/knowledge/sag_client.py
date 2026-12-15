# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Retired original SAG transport; only shared error/transport imports remain."""

from .retrieval_http import JsonConnection, RetrievalUnavailableError

__all__ = ["JsonConnection", "RetrievalUnavailableError"]
