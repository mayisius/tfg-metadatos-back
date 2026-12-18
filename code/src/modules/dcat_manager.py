# external imports
import json
from pathlib import Path
from typing import Any
# internal imports
from src.data_models.dcat.dcat_model import DCATModel
from src.data_models.dcat.dcat_dataset_model import DCATDataset
from src.data_models.dcat.dcat_distribution_model import DCATDistribution
from src.data_models.dcat.dcat_catalog_record_model import DCATCatalogRecord
from src.data_models.dcat.dcat_data_service_model import DCATDataService
from src.data_models.dcat.dcat_catalog_model import DCATCatalog
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.data_models.dcat.literal_value_model import LiteralValue
from src.data_models.dcat.dcat_models_common import (
    FOAFAgent,
    VCardKind,
)


class DCATManager:
    """
    Orchestrates the construction of a DCAT model and its serialization to JSON-LD.
    Provides a high-level API to set, add and apply metadata to the model components.
    """

    def __init__(self, dataset_url: str, dcat_model: DCATModel | None = None):
        """
        Initializes the manager with the dataset URL and an optional existing model.
        """

        self._dataset_url = dataset_url
        self._dcat_model =dcat_model or DCATModel()
        self._ensure_dataset_url()
    
    def set_catalog(self, catalog: DCATCatalog) -> None:
        """
        Assigns the catalog to the model.
        """

        self._dcat_model.catalog = catalog

    def set_dataset(self, dataset: DCATDataset) -> None:
        """
        Assigns the dataset to the model and ensures the dataset URL is set.
        """

        self._dcat_model.dataset = dataset
        self._ensure_dataset_url()

    def set_catalog_record(self, catalog_record: DCATCatalogRecord) -> None:
        """
        Assigns the catalog record to the model.
        """

        self._dcat_model.catalog_record = catalog_record

    def add_agent(self, agent: FOAFAgent) -> None:
        """
        Adds an agent to the model.
        """

        self._dcat_model.agents.append(agent)

    def add_contact_point(self, contact_point: VCardKind) -> None:
        """
        Adds a contact point to the model.
        """

        self._dcat_model.contact_points.append(contact_point)
    
    def add_distribution(self, distribution: DCATDistribution) -> None:
        """
        Adds a distribution to the model and links it to the dataset automatically.
        """

        self._dcat_model.distributions.append(distribution)

        if distribution.node_id is None:
            return

        if self._dcat_model.dataset is None:
            self._dcat_model.dataset = DCATDataset()

        self._dcat_model.dataset.distributions.append(
            LinkedResource(distribution.node_id)
        )

    def add_data_service(self, data_service: DCATDataService) -> None:
        """
        Adds a data service to the model and links it to the catalog automatically.
        """

        self._dcat_model.data_services.append(data_service)

        if self._dcat_model.catalog is None or data_service.node_id is None:
            return

        self._dcat_model.catalog.services.append(LinkedResource(data_service.node_id))
    
    def add_keyword(self, keyword: str, language: str = "es") -> None:
        """
        Adds a keyword to the dataset, creating the dataset if it does not exist.
        """

        if self._dcat_model.dataset is None:
            self._dcat_model.dataset = DCATDataset()

        self._dcat_model.dataset.keywords.append(
            LiteralValue(value=keyword, language=language)
        )
    
    def generate_jsonld(self) -> dict[str, Any]:
        """
        Returns the JSON-LD document as a Python dictionary.
        """

        return self._dcat_model.to_jsonld()

    def generate_jsonld_text(self, indent: int = 2) -> str:
        """
        Returns the JSON-LD document as a formatted JSON string.
        """

        return json.dumps(
            self.generate_jsonld(),
            ensure_ascii=False,
            indent=indent,
        )
    
    def save_jsonld(self, output_path: str | Path) -> None:
        """
        Writes the JSON-LD document to a file at the given path.
        """

        Path(output_path).write_text(
            self.generate_jsonld_text(),
            encoding="utf-8",
        )
    
    def _ensure_dataset_url(self) -> None:
        """
        Ensures the dataset URL is always present as the first landing page of the dataset.
        """

        if self._dcat_model.dataset is None:
            self._dcat_model.dataset = DCATDataset()

        landing_page = LinkedResource(self._dataset_url)
        if landing_page not in self._dcat_model.dataset.landing_pages:
            self._dcat_model.dataset.landing_pages.insert(0, landing_page)
