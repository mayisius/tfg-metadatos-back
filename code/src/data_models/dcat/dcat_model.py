from __future__ import annotations
# Añadido por Maya para probar porque Python 3.12 no funciona para ejecutar el código de prueba
# external imports
from typing import Any
from dataclasses import dataclass, field
# internal imports
from src.data_models.dcat.dcat_dataset_model import DCATDataset
from src.data_models.dcat.dcat_dataset_series_model import DCATDatasetSeries
from src.data_models.dcat.dcat_distribution_model import DCATDistribution
from src.data_models.dcat.dcat_catalog_record_model import DCATCatalogRecord
from src.data_models.dcat.dcat_data_service_model import DCATDataService
from src.data_models.dcat.dcat_catalog_model import DCATCatalog
from src.data_models.dcat.dcat_models_common import *
from src.utilities.utils import (
    clean_empty_values,
    find_used_prefixes
)


@dataclass
class DCATModel:
    """
    Root model that assembles all DCAT components into a single JSON-LD
    document. Holds the RDF vocabulary prefixes (context) and all nodes that
    form the catalog graph.
    """

    # Maps vocabulary prefixes to their full URIs for JSON-LD context
    context: dict[str, str] = field(default_factory=lambda: {
        "adms": "http://www.w3.org/ns/adms#",
        "dcat": "http://www.w3.org/ns/dcat#",
        "dcatap": "http://data.europa.eu/r5r/",
        "dct": "http://purl.org/dc/terms/",
        "dctype": "http://purl.org/dc/dcmitype/",
        "eli": "http://data.europa.eu/eli/ontology#",
        "foaf": "http://xmlns.com/foaf/0.1/",
        "locn": "http://www.w3.org/ns/locn#",
        "odrl": "http://www.w3.org/ns/odrl/2/",
        "owl": "http://www.w3.org/2002/07/owl#",
        "prov": "http://www.w3.org/ns/prov#",
        "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
        "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
        "skos": "http://www.w3.org/2004/02/skos/core#",
        "spdx": "http://spdx.org/rdf/terms#",
        "time": "http://www.w3.org/2006/time#",
        "vcard": "http://www.w3.org/2006/vcard/ns#",
        "xsd": "http://www.w3.org/2001/XMLSchema#",
    })
    catalog: DCATCatalog | None = None
    agents: list[FOAFAgent] = field(default_factory=list)
    activities: list[DCATActivity] = field(default_factory=list)
    attributions: list[DCATAttribution] = field(default_factory=list)
    checksums: list[DCATChecksum] = field(default_factory=list)
    concepts: list[DCATConcept] = field(default_factory=list)
    concept_schemes: list[DCATConceptScheme] = field(default_factory=list)
    contact_points: list[VCardKind] = field(default_factory=list)
    dataset: DCATDataset | None = None
    dataset_series: list[DCATDatasetSeries] = field(default_factory=list)
    documents: list[DCATDocument] = field(default_factory=list)
    distributions: list[DCATDistribution] = field(default_factory=list)
    data_services: list[DCATDataService] = field(default_factory=list)
    identifiers: list[DCATIdentifier] = field(default_factory=list)
    legal_resources: list[DCATLegalResource] = field(default_factory=list)
    licences: list[DCATLicenceDocument] = field(default_factory=list)
    locations: list[DCATLocation] = field(default_factory=list)
    policies: list[DCATPolicy] = field(default_factory=list)
    provenance_statements: list[DCATProvenanceStatement] = field(default_factory=list)
    relationships: list[DCATRelationship] = field(default_factory=list)
    rights_statements: list[DCATRightsStatement] = field(default_factory=list)
    roles: list[DCATRole] = field(default_factory=list)
    standards: list[DCATStandard] = field(default_factory=list)
    catalog_record: DCATCatalogRecord | None = None
    

    def to_jsonld(self) -> dict[str, Any]:
        """
        Builds the JSON-LD document by serializing all nodes into a single
        @graph, skipping None values and cleaning empty fields from the output.
        """

        graph = []
        for node in [
            self.catalog,
            *self.agents,
            *self.activities,
            *self.attributions,
            *self.checksums,
            *self.concepts,
            *self.concept_schemes,
            *self.contact_points,
            self.dataset,
            *self.dataset_series,
            *self.documents,
            *self.distributions,
            *self.data_services,
            *self.identifiers,
            *self.legal_resources,
            *self.licences,
            *self.locations,
            *self.policies,
            *self.provenance_statements,
            *self.relationships,
            *self.rights_statements,
            *self.roles,
            *self.standards,
            self.catalog_record,
        ]:
            if node is not None:
                graph.append(clean_empty_values(node.to_jsonld()))

        # Build the full document and filter the context to only used prefixes
        jsonld = clean_empty_values({
            "@context": self.context,
            "@graph": graph,
        })

        used_prefixes = find_used_prefixes(jsonld["@graph"], self.context)
        jsonld["@context"] = {
            prefix: uri
            for prefix, uri in self.context.items()
            if prefix in used_prefixes
        }

        return jsonld


@dataclass
class DCATActivity:
    """
    Represents a dataset-related activity serialized as a `prov:Activity` in JSON-LD.
    """
    
    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "prov:Activity",
        }

@dataclass
class DCATAttribution:
    """
    Represents a PROV attribution linking an agent to a DCAT resource with a specific role.
    """

    node_id: str | None = None
    agent: LinkedResource | None = None
    had_role: LinkedResource | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "prov:Attribution",
            "prov:agent": jsonld_value(self.agent),
            "dcat:hadRole": jsonld_value(self.had_role),
        }

@dataclass
class DCATChecksum:
    """
    Represents an SPDX checksum used to describe the integrity of a DCAT distribution.
    """

    node_id: str | None = None
    algorithm: LinkedResource | None = None
    checksum_value: LiteralValue | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "spdx:Checksum",
            "spdx:algorithm": jsonld_value(self.algorithm),
            "spdx:checksumValue": jsonld_value(self.checksum_value),
        }

@dataclass
class DCATConcept:
    """
    Represents a SKOS concept used to describe controlled vocabulary values in DCAT metadata.
    """

    node_id: str | None = None
    pref_label: LiteralValue | list[LiteralValue] | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "skos:Concept",
            "skos:prefLabel": jsonld_value(self.pref_label),
        }

@dataclass
class DCATConceptScheme:
    """
    Represents a SKOS concept scheme used to group controlled vocabulary concepts in DCAT metadata.
    """

    node_id: str | None = None
    title: LiteralValue | list[LiteralValue] | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "skos:ConceptScheme",
            "dct:title": jsonld_value(self.title),
        }

@dataclass
class DCATDocument:
    """
    Represents a FOAF document referenced by DCAT metadata.
    """

    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "foaf:Document",
        }

@dataclass
class DCATGeometry:
    """
    Represents a typed geometry value used to describe spatial metadata in DCAT.
    """

    value: str | None = None
    datatype: str | None = None

    def to_jsonld(self) -> dict[str, str | None]:
        return {
            "@value": self.value,
            "@type": self.datatype,
        }

@dataclass
class DCATIdentifier:
    """
    Represents an ADMS identifier used to provide a formal notation for a DCAT resource.
    """

    node_id: str | None = None
    notation: LiteralValue | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "adms:Identifier",
            "skos:notation": jsonld_value(self.notation),
        }

@dataclass
class DCATLegalResource:
    """
    Represents an ELI legal resource referenced by DCAT metadata.
    """

    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "eli:LegalResource",
        }

@dataclass
class DCATLicenceDocument:
    """
    Represents a DCT license document used to describe the licensing terms of a DCAT resource.
    """

    node_id: str | None = None
    license_type: LinkedResource | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dct:LicenseDocument",
            "dct:type": jsonld_value(self.license_type),
        }

@dataclass
class DCATLocation:
    """
    Represents a DCT location used to describe spatial coverage in DCAT metadata.
    """

    node_id: str | None = None
    bbox: DCATGeometry | None = None
    centroid: DCATGeometry | None = None
    geometry: DCATGeometry | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dct:Location",
            "dcat:bbox": jsonld_value(self.bbox),
            "dcat:centroid": jsonld_value(self.centroid),
            "locn:geometry": jsonld_value(self.geometry),
        }

@dataclass
class DCATPolicy:
    """
    Represents an ODRL policy used to describe usage rules or constraints for a DCAT resource.
    """

    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "odrl:Policy",
        }

@dataclass
class DCATProvenanceStatement:
    """
    Represents a DCT provenance statement used to describe the origin or history of a DCAT resource.
    """

    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dct:ProvenanceStatement",
        }

@dataclass
class DCATRelationship:
    """
    Represents a DCAT relationship linking a resource to another resource with a specific role.
    """

    node_id: str | None = None
    relation: LinkedResource | None = None
    had_role: LinkedResource | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:Relationship",
            "dct:relation": jsonld_value(self.relation),
            "dcat:hadRole": jsonld_value(self.had_role),
        }

@dataclass
class DCATRightsStatement:
    """
    Represents a DCT rights statement used to describe access or usage rights for a DCAT resource.
    """

    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dct:RightsStatement",
        }

@dataclass
class DCATRole:
    """
    Represents a DCAT role used to describe the function of an agent or resource in metadata.
    """

    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dcat:Role",
        }

@dataclass
class DCATStandard:
    """
    Represents a DCT standard referenced by DCAT metadata.
    """

    node_id: str | None = None

    def to_jsonld(self) -> dict[str, Any]:
        return {
            "@id": self.node_id,
            "@type": "dct:Standard",
        }
