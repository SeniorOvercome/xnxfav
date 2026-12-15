# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Observe approved evidence reads after the domain has validated tool access."""

from .instrumentation import traced


@traced("tool.evidence_read", "tool")
def read_item(tool: str, values: dict, key: str):
    return values[key]
