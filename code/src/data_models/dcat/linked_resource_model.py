# external imports
from dataclasses import dataclass
# internal imports


@dataclass
class LinkedResource:
    """
    Represents a link to an external resource by its URI. Used when a field
    points to another resource instead of containing data directly.
    """

    resource_id: str | None = None

    def to_jsonld(self) -> dict[str, str | None]:
        return {"@id": self.resource_id}
