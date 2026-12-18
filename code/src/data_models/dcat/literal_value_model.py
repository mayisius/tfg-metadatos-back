# external imports
from dataclasses import dataclass
# internal imports


@dataclass
class LiteralValue:
    """
    Represents a text value enriched with language and/or data type. Used for
    titles, descriptions, dates and any value that is not a link.
    """
    
    value: str | None = None
    language: str | None = None
    datatype: str | None = None

    def to_jsonld(self) -> dict[str, str | None]:
        return {
            "@value": self.value,
            "@language": self.language,
            "@type": self.datatype,
        }
