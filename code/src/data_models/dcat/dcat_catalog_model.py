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
class DCATCatalog:
    """
    Represents a DCAT catalog containing datasets, services and records. Acts as
    the root container that groups and describes all available data resources.
    """
    
    node_id: str | None = None
    applicable_legislation: list[LinkedResource] = field(default_factory=list)
    catalogues: list[LinkedResource] = field(default_factory=list)
    creator: LinkedResource | None = None
    title: LiteralValue | None = None
    description: LiteralValue | None = None
    publisher: LinkedResource | None = None
    spatial: list[LinkedResource] = field(default_factory=list)
    has_part: list[LinkedResource] = field(default_factory=list)
    language: list[LinkedResource] = field(default_factory=list)
    homepage: LinkedResource | None = None
    license: LinkedResource | None = None
    modified: LiteralValue | None = None
    issued: LiteralValue | None = None
    rights: list[LinkedResource] = field(default_factory=list)
    temporal: list[PeriodOfTime] = field(default_factory=list)
    themes: list[LinkedResource] = field(default_factory=list)
    datasets: list[LinkedResource] = field(default_factory=list)
    services: list[LinkedResource] = field(default_factory=list)
    records: list[LinkedResource] = field(default_factory=list)


    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:Catalog",
            "dcatap:applicableLegislation": jsonld_value(self.applicable_legislation),
            "dcat:catalog": jsonld_value(self.catalogues),
            "dct:creator": jsonld_value(self.creator),
            "dct:title": jsonld_value(self.title),
            "dct:description": jsonld_value(self.description),
            "dct:publisher": jsonld_value(self.publisher),
            "dct:spatial": jsonld_value(self.spatial),
            "dct:hasPart": jsonld_value(self.has_part),
            "dct:language": jsonld_value(self.language),
            "foaf:homepage": jsonld_value(self.homepage),
            "dct:license": jsonld_value(self.license),
            "dct:modified": jsonld_value(self.modified),
            "dct:issued": jsonld_value(self.issued),
            "dct:rights": jsonld_value(self.rights),
            "dct:temporal": jsonld_value(self.temporal),
            "dcat:themeTaxonomy": jsonld_value(self.themes),
            "dcat:dataset": jsonld_value(self.datasets),
            "dcat:service": jsonld_value(self.services),
            "dcat:record": jsonld_value(self.records),
        }
