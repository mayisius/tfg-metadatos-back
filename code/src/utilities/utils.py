# external imports
from typing import Any
import json
# internal imports
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.data_models.dcat.literal_value_model import LiteralValue


def clean_empty_values(value: Any) -> Any:
    """
    Recursively removes None values, empty lists and empty dicts from a data
    structure. Used before generating JSON-LD output to avoid polluting it with empty fields.
    """
    if isinstance(value, list):
        clean_list = [clean_empty_values(item) for item in value]
        return [
            item for item in clean_list
            if item is not None and item != [] and item != {}
        ]

    if isinstance(value, dict):
        clean_dict = {
            key: clean_empty_values(item)
            for key, item in value.items()
        }
        return {
            key: item for key, item in clean_dict.items()
            if item is not None and item != [] and item != {}
        }

    return value


def jsonld_value(value: Any) -> Any:
    """
    Internal helper that converts any model field to its JSON-LD representation.
    Handles None values, lists and objects with to_jsonld method recursively.
    """
    if value is None:
        return None

    if isinstance(value, list):
        return [jsonld_value(item) for item in value]

    if hasattr(value, "to_jsonld"):
        return value.to_jsonld()

    return value


def access_rights_value(value: LinkedResource | None) -> dict[str, str | None] | None:
    """
    Internal helper that converts an access rights resource to its JSON-LD
    representation. Kept separate from _jsonld_value to allow specific access
    rights logic in the future.
    """
    
    if value is None:
        return None

    return value.to_jsonld()


def find_used_prefixes(graph: list, context: dict[str, str]) -> set[str]:
    """
    Internal helper that scans the JSON-LD graph and returns only the prefixes actually used
    """
    
    graph_text = json.dumps(graph)
    return {prefix for prefix in context if f'"{prefix}:' in graph_text}


def literal(value: str | None, language: str = "es") -> LiteralValue | None:
    """
    Internal helper that converts a string to a LiteralValue with the given language.
    """

    if value is None:
        return None
    return LiteralValue(value=value, language=language)


def date_literal(value: str | None) -> LiteralValue | None:
    """
    Internal helper that converts a date string to a LiteralValue with the correct XSD datatype.
    """

    if value is None:
        return None
    datatype = "xsd:dateTime" if "T" in value else "xsd:date"
    return LiteralValue(value=value, language=None, datatype=datatype)


def append_unique(values: list[LinkedResource], value: LinkedResource) -> None:
    """
    Internal helper that appends a LinkedResource to a list only if it is not already present.
    """

    if value not in values:
        values.append(value)