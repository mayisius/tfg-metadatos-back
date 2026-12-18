# external imports
from typing import Any
from dataclasses import dataclass, field
# internal imports
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.data_models.dcat.literal_value_model import LiteralValue
from src.utilities.utils import (
    jsonld_value
)


@dataclass
class DCATDistribution:
    """
    Represents a specific downloadable or accessible form of a dataset. A
    dataset can have multiple distributions, each with a different format, media
    type or access method.
    """

    node_id: str | None = None
    access_url: LinkedResource | None = None
    applicable_legislation: list[LinkedResource] = field(default_factory=list)
    availability: LinkedResource | None = None
    byte_size: int | None = None
    checksum: LinkedResource | None = None
    compress_format: LinkedResource | None = None
    conforms_to: list[LinkedResource] = field(default_factory=list)
    title: LiteralValue | None = None
    description: LiteralValue | None = None
    documentation: list[LinkedResource] = field(default_factory=list)
    download_urls: list[LinkedResource] = field(default_factory=list)
    format: LinkedResource | None = None
    media_type: LinkedResource | None = None
    issued: LiteralValue | None = None
    modified: LiteralValue | None = None
    license: LinkedResource | None = None
    has_policy: LinkedResource | None = None
    language: list[LinkedResource] = field(default_factory=list)
    linked_schemas: list[LinkedResource] = field(default_factory=list)
    packaging_format: LinkedResource | None = None
    rights: list[LinkedResource] = field(default_factory=list)
    spatial_resolution_in_meters: str | None = None
    status: LinkedResource | None = None
    temporal_resolution: str | None = None
    access_service: LinkedResource | None = None


    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:Distribution",
            "dcat:accessURL": jsonld_value(self.access_url),
            "dcatap:applicableLegislation": jsonld_value(self.applicable_legislation),
            "dcatap:availability": jsonld_value(self.availability),
            "dcat:byteSize": self.byte_size,
            "spdx:checksum": jsonld_value(self.checksum),
            "dcat:compressFormat": jsonld_value(self.compress_format),
            "dct:conformsTo": jsonld_value(self.conforms_to + self.linked_schemas),
            "dct:title": jsonld_value(self.title),
            "dct:description": jsonld_value(self.description),
            "foaf:page": jsonld_value(self.documentation),
            "dcat:downloadURL": jsonld_value(self.download_urls),
            "dct:format": jsonld_value(self.format),
            "dcat:mediaType": jsonld_value(self.media_type),
            "dct:issued": jsonld_value(self.issued),
            "dct:modified": jsonld_value(self.modified),
            "dct:license": jsonld_value(self.license),
            "odrl:hasPolicy": jsonld_value(self.has_policy),
            "dct:language": jsonld_value(self.language),
            "dcat:packageFormat": jsonld_value(self.packaging_format),
            "dct:rights": jsonld_value(self.rights),
            "dcat:spatialResolutionInMeters": self.spatial_resolution_in_meters,
            "adms:status": jsonld_value(self.status),
            "dcat:temporalResolution": self.temporal_resolution,
            "dcat:accessService": jsonld_value(self.access_service),
        }