# external imports
from typing import Any
from dataclasses import dataclass, field
# internal imports
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.data_models.dcat.literal_value_model import LiteralValue
from src.data_models.dcat.period_of_time_model import PeriodOfTime
from src.utilities.utils import (
    jsonld_value,
    access_rights_value
)


@dataclass
class DCATDataService:
    """
    Represents a data service (API or endpoint) that provides access to one or
    more datasets. Used to describe web services that expose data through a
    defined interface.
    """

    node_id: str | None = None
    applicable_legislation: list[LinkedResource] = field(default_factory=list)
    title: LiteralValue | None = None
    description: LiteralValue | None = None
    documentation: list[LinkedResource] = field(default_factory=list)
    publisher: LinkedResource | None = None
    license: LinkedResource | None = None
    access_rights: LinkedResource | None = None
    conforms_to: list[LinkedResource] = field(default_factory=list)
    endpoint_urls: list[LinkedResource] = field(default_factory=list)
    endpoint_descriptions: list[LinkedResource] = field(default_factory=list)
    formats: list[LinkedResource] = field(default_factory=list)
    landing_pages: list[LinkedResource] = field(default_factory=list)
    serves_dataset: list[LinkedResource] = field(default_factory=list)
    contact_points: list[LinkedResource] = field(default_factory=list)
    themes: list[LinkedResource] = field(default_factory=list)
    keywords: list[LiteralValue] = field(default_factory=list)

    # Converts the data service to JSON-LD format using the dcat:DataService type
    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:DataService",
            "dcatap:applicableLegislation": jsonld_value(self.applicable_legislation),
            "dct:title": jsonld_value(self.title),
            "dct:description": jsonld_value(self.description),
            "foaf:page": jsonld_value(self.documentation),
            "dct:publisher": jsonld_value(self.publisher),
            "dct:license": jsonld_value(self.license),
            "dct:accessRights": access_rights_value(self.access_rights),
            "dct:conformsTo": jsonld_value(self.conforms_to),
            "dcat:endpointURL": jsonld_value(self.endpoint_urls),
            "dcat:endpointDescription": jsonld_value(self.endpoint_descriptions),
            "dct:format": jsonld_value(self.formats),
            "dcat:landingPage": jsonld_value(self.landing_pages),
            "dcat:servesDataset": jsonld_value(self.serves_dataset),
            "dcat:contactPoint": jsonld_value(self.contact_points),
            "dcat:theme": jsonld_value(self.themes),
            "dcat:keyword": jsonld_value(self.keywords),
        }

