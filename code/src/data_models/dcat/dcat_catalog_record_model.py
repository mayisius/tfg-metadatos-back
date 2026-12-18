# external imports
from typing import Any
from dataclasses import dataclass, field
# internal imports
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.data_models.dcat.literal_value_model import LiteralValue
from src.data_models.dcat.period_of_time_model import PeriodOfTime
from src.utilities.utils import (
    jsonld_value
)



@dataclass
class DCATCatalogRecord:
    """
    Represents a catalog record that tracks when and how a resource was added or
    modified. Stores metadata about the metadata itself: registration date, last
    update and change type.
    """

    node_id: str | None = None
    primary_topic: LinkedResource | None = None
    change_type: LinkedResource | None = None
    title: LiteralValue | None = None
    description: LiteralValue | None = None
    language: list[LinkedResource] = field(default_factory=list)
    conforms_to: list[LinkedResource] = field(default_factory=list)
    source_metadata: LinkedResource | None = None
    issued: LiteralValue | None = None
    modified: LiteralValue | None = None

    # Converts the catalog record to JSON-LD format using the dcat:CatalogRecord type
    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:CatalogRecord",
            "foaf:primaryTopic": jsonld_value(self.primary_topic),
            "adms:status": jsonld_value(self.change_type),
            "dct:title": jsonld_value(self.title),
            "dct:description": jsonld_value(self.description),
            "dct:language": jsonld_value(self.language),
            "dct:conformsTo": jsonld_value(self.conforms_to),
            "dct:source": jsonld_value(self.source_metadata),
            "dct:issued": jsonld_value(self.issued),
            "dct:modified": jsonld_value(self.modified),
        }
