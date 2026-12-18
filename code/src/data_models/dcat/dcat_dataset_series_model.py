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
class DCATDatasetSeries:
    """
    Represents a DCAT dataset series used to group related datasets published over time.
    """

    node_id: str | None = None
    applicable_legislation: list[LinkedResource] = field(default_factory=list)
    contact_points: list[LinkedResource] = field(default_factory=list)
    title: LiteralValue | None = None
    description: LiteralValue | None = None
    frequency: LinkedResource | None = None
    spatial: list[LinkedResource] = field(default_factory=list)
    modified: LiteralValue | None = None
    publisher: LinkedResource | None = None
    issued: LiteralValue | None = None
    temporal: list[PeriodOfTime] = field(default_factory=list)

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:DatasetSeries",
            "dcatap:applicableLegislation": jsonld_value(self.applicable_legislation),
            "dcat:contactPoint": jsonld_value(self.contact_points),
            "dct:title": jsonld_value(self.title),
            "dct:description": jsonld_value(self.description),
            "dct:accrualPeriodicity": jsonld_value(self.frequency),
            "dct:spatial": jsonld_value(self.spatial),
            "dct:modified": jsonld_value(self.modified),
            "dct:publisher": jsonld_value(self.publisher),
            "dct:issued": jsonld_value(self.issued),
            "dct:temporal": jsonld_value(self.temporal),
        }
