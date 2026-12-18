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
class DCATDataset:
    """
    Represents a DCAT dataset with all its descriptive metadata. Central entity
    of the catalog that describes a collection of data including its access
    rights, distributions, temporal and spatial coverage.
    """
    
    node_id: str | None = None
    applicable_legislation: list[LinkedResource] = field(default_factory=list)
    access_rights: LinkedResource | None = None
    conforms_to: list[LinkedResource] = field(default_factory=list)
    contact_points: list[LinkedResource] = field(default_factory=list)
    creators: list[LinkedResource] = field(default_factory=list)
    distributions: list[LinkedResource] = field(default_factory=list)
    title: LiteralValue | None = None
    description: LiteralValue | None = None
    documentation: list[LinkedResource] = field(default_factory=list)
    frequency: LinkedResource | None = None
    spatial: list[LinkedResource] = field(default_factory=list)
    has_versions: list[LinkedResource] = field(default_factory=list)
    identifier: str | list[str] | None = None
    in_series: list[LinkedResource] = field(default_factory=list)
    is_referenced_by: list[LinkedResource] = field(default_factory=list)
    keywords: list[LiteralValue] = field(default_factory=list)
    landing_pages: list[LinkedResource] = field(default_factory=list)
    language: list[LinkedResource] = field(default_factory=list)
    license: LinkedResource | None = None
    modified: LiteralValue | None = None
    other_identifiers: list[LinkedResource] = field(default_factory=list)
    provenance: list[LinkedResource] = field(default_factory=list)
    publisher: LinkedResource | None = None
    issued: LiteralValue | None = None
    qualified_attributions: list[LinkedResource] = field(default_factory=list)
    qualified_relations: list[LinkedResource] = field(default_factory=list)
    related_resources: list[LinkedResource] = field(default_factory=list)
    samples: list[LinkedResource] = field(default_factory=list)
    source: LinkedResource | None = None
    spatial_resolution_in_meters: str | None = None
    temporal: list[PeriodOfTime] = field(default_factory=list)
    temporal_resolution: str | None = None
    themes: list[LinkedResource] = field(default_factory=list)
    dataset_type: list[LinkedResource] = field(default_factory=list)
    version: LiteralValue | None = None
    version_notes: list[LiteralValue] = field(default_factory=list)
    was_generated_by: list[LinkedResource] = field(default_factory=list)


    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:Dataset",
            "dcatap:applicableLegislation": jsonld_value(self.applicable_legislation),
            "dct:accessRights": access_rights_value(self.access_rights),
            "dct:conformsTo": jsonld_value(self.conforms_to),
            "dcat:contactPoint": jsonld_value(self.contact_points),
            "dct:creator": jsonld_value(self.creators),
            "dcat:distribution": jsonld_value(self.distributions),
            "dct:identifier": self.identifier,
            "dct:title": jsonld_value(self.title),
            "dct:description": jsonld_value(self.description),
            "foaf:page": jsonld_value(self.documentation),
            "dct:accrualPeriodicity": jsonld_value(self.frequency),
            "dct:spatial": jsonld_value(self.spatial),
            "dcat:hasVersion": jsonld_value(self.has_versions),
            "dcat:inSeries": jsonld_value(self.in_series),
            "dct:isReferencedBy": jsonld_value(self.is_referenced_by),
            "dcat:keyword": jsonld_value(self.keywords),
            "dcat:landingPage": jsonld_value(self.landing_pages),
            "dct:language": jsonld_value(self.language),
            "dct:license": jsonld_value(self.license),
            "dct:modified": jsonld_value(self.modified),
            "adms:identifier": jsonld_value(self.other_identifiers),
            "dct:provenance": jsonld_value(self.provenance),
            "dct:publisher": jsonld_value(self.publisher),
            "dct:issued": jsonld_value(self.issued),
            "prov:qualifiedAttribution": jsonld_value(self.qualified_attributions),
            "dcat:qualifiedRelation": jsonld_value(self.qualified_relations),
            "dct:relation": jsonld_value(self.related_resources),
            "adms:sample": jsonld_value(self.samples),
            "dct:source": jsonld_value(self.source),
            "dcat:spatialResolutionInMeters": self.spatial_resolution_in_meters,
            "dct:temporal": jsonld_value(self.temporal),
            "dcat:temporalResolution": self.temporal_resolution,
            "dcat:theme": jsonld_value(self.themes),
            "dct:type": jsonld_value(self.dataset_type),
            "dcat:version": jsonld_value(self.version),
            "adms:versionNotes": jsonld_value(self.version_notes),
            "prov:wasGeneratedBy": jsonld_value(self.was_generated_by),
        }
