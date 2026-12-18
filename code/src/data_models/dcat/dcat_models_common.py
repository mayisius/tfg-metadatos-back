# external imports
from typing import Any
from dataclasses import dataclass
# internal imports
from src.data_models.dcat.literal_value_model import LiteralValue
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.utilities.utils import (
    jsonld_value
)

@dataclass
class FOAFAgent:
    """
    Represents an agent (organization, person or system) following the FOAF vocabulary.
    Used to describe publishers, creators and other responsible parties in the catalog.
    """

    node_id: str | None = None
    name: LiteralValue | list[LiteralValue] | None = None
    agent_type: LinkedResource | None = None
    homepage: LinkedResource | None = None

    def to_jsonld(self) -> dict[str, Any]:
        """
        Converts the agent to JSON-LD format using the `foaf:Agent` type.
        """

        return {
            "@id": self.node_id,
            "@type": "foaf:Agent",
            "foaf:name": jsonld_value(self.name),
            "dct:type": jsonld_value(self.agent_type),
            "foaf:homepage": jsonld_value(self.homepage),
        }

@dataclass
class VCardKind:
    """
    Represents a contact card following the vCard vocabulary.
    Used to store contact information for dataset or catalog responsible parties.
    """

    node_id: str | None = None
    full_name: LiteralValue | None = None
    email: LiteralValue | None = None
    telephone: LiteralValue | None = None
    url: LinkedResource | None = None
    country_name: LiteralValue | None = None
    locality: LiteralValue | None = None
    region: LiteralValue | None = None
    postal_code: LiteralValue | None = None
    street_address: LiteralValue | None = None

    def to_jsonld(self) -> dict[str, Any]:
        """
        Converts the contact card to JSON-LD format using the `vcard:Kind` type.
        """

        return {
            "@id": self.node_id,
            "@type": "vcard:Kind",
            "vcard:fn": jsonld_value(self.full_name),
            "vcard:hasEmail": jsonld_value(self.email),
            "vcard:hasTelephone": jsonld_value(self.telephone),
            "vcard:url": jsonld_value(self.url),
            "vcard:country-name": jsonld_value(self.country_name),
            "vcard:locality": jsonld_value(self.locality),
            "vcard:region": jsonld_value(self.region),
            "vcard:postal-code": jsonld_value(self.postal_code),
            "vcard:street-address": jsonld_value(self.street_address),
        }
    