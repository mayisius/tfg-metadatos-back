from dataclasses import dataclass
from typing import Any


@dataclass
class FieldEvidence:
    """
    Tracks why a metadata value was filled without using an LLM.
    """

    field_name: str
    value: Any
    source: str
    confidence: float
    method: str

