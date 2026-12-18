from pathlib import Path
from urllib.parse import unquote, urlparse

from src.components.dcat_field_mapper import DCATFieldMapper
from src.components.file_type_detector import FileTypeDetector
from src.components.metadata_enricher import MetadataEnricher
from src.components.vocabulary_matcher import VocabularyMatcher
from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.data_models.dcat.dcat_catalog_model import DCATCatalog
from src.data_models.dcat.dcat_catalog_record_model import DCATCatalogRecord
from src.data_models.dcat.dcat_models_common import FOAFAgent
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.data_models.dcat.literal_value_model import LiteralValue
from src.modules.dcat_manager import DCATManager
from src.extractors.archive_metadata_provider import ArchiveMetadataProvider
from src.extractors.csv_metadata_provider import CSVMetadataProvider
from src.extractors.excel_metadata_provider import ExcelMetadataProvider
from src.extractors.file_metadata_provider import FileMetadataProvider
from src.extractors.generic_metadata_provider import GenericMetadataProvider
from src.extractors.json_metadata_provider import JSONMetadataProvider
from src.extractors.netcdf_metadata_provider import NetCDFMetadataProvider
from src.extractors.parquet_metadata_provider import ParquetMetadataProvider
from src.extractors.shapefile_zip_metadata_provider import ShapefileZipMetadataProvider
from src.extractors.text_metadata_provider import TextMetadataProvider
from src.extractors.wfs_metadata_provider import WFSMetadataProvider
from src.extractors.xml_metadata_provider import XMLMetadataProvider


class MetadataGenerationPipeline:
    """
    First deterministic pass: file extraction, controlled vocabulary matching and DCAT mapping.
    """

    def __init__(self, providers: list[FileMetadataProvider] | None = None):
        detector = FileTypeDetector()
        matcher = VocabularyMatcher()
        self.providers = providers or [
            CSVMetadataProvider(detector, matcher),
            JSONMetadataProvider(detector, matcher),
            TextMetadataProvider(detector, matcher),
            WFSMetadataProvider(detector, matcher),
            XMLMetadataProvider(detector, matcher),
            ExcelMetadataProvider(detector, matcher),
            ShapefileZipMetadataProvider(detector, matcher),
            ArchiveMetadataProvider(detector, matcher),
            ParquetMetadataProvider(detector, matcher),
            NetCDFMetadataProvider(detector, matcher),
            GenericMetadataProvider(detector, matcher),
        ]
        self.mapper = DCATFieldMapper()
        self.enricher = MetadataEnricher(matcher)

    def extract(self, file_path: str | Path) -> ExtractedMetadata:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(path)
        provider = self._provider_for(path)
        return provider.extract(path)

    def build_manager(
        self,
        file_path: str | Path,
        dataset_url: str | None = None,
        dataset_id: str | None = None,
        distribution_id: str | None = None,
        checksum_id: str | None = None,
        location_id: str | None = None,
        catalog_id: str | None = None,
        catalog_title: str | None = None,
        catalog_description: str | None = None,
        catalog_homepage: str | None = None,
        publisher_id: str | None = None,
        publisher_name: str | None = None,
        publisher_homepage: str | None = None,
        creator_id: str | None = None,
        creator_name: str | None = None,
        creator_homepage: str | None = None,
        title: str | None = None,
        description: str | None = None,
        license_uri: str | None = None,
        access_rights_uri: str | None = None,
        source_uri: str | None = None,
        documentation_uris: list[str] | None = None,
        theme_uris: list[str] | None = None,
        spatial_uris: list[str] | None = None,
        language_uris: list[str] | None = None,
        keywords: list[str] | None = None,
        frequency_uri: str | None = None,
        record_id: str | None = None,
    ) -> tuple[DCATManager, ExtractedMetadata]:
        metadata = self.extract(file_path)
        if dataset_url:
            metadata.access_uri = dataset_url
            metadata.title = self._title_from_dataset_url(dataset_url) or metadata.title
        if dataset_id:
            metadata.dataset_uri = dataset_id
        uri_base = (metadata.dataset_uri or metadata.access_uri or "").rstrip("#/")
        if uri_base:
            metadata.distribution_uri = distribution_id or f"{uri_base}#distribution"
            metadata.checksum_uri = checksum_id or f"{uri_base}#checksum-sha256"
            metadata.location_uri = location_id or f"{uri_base}#location"
        self.enricher.enrich(metadata)
        self._apply_overrides(
            metadata=metadata,
            catalog_id=catalog_id,
            catalog_title=catalog_title,
            catalog_description=catalog_description,
            catalog_homepage=catalog_homepage,
            publisher_id=publisher_id,
            publisher_name=publisher_name,
            publisher_homepage=publisher_homepage,
            creator_id=creator_id,
            creator_name=creator_name,
            creator_homepage=creator_homepage,
            title=title,
            description=description,
            license_uri=license_uri,
            access_rights_uri=access_rights_uri,
            source_uri=source_uri,
            documentation_uris=documentation_uris,
            theme_uris=theme_uris,
            spatial_uris=spatial_uris,
            language_uris=language_uris,
            keywords=keywords,
            frequency_uri=frequency_uri,
        )
        manager = DCATManager(metadata.access_uri or metadata.dataset_uri or metadata.file_path.resolve().as_uri())

        publisher_resource = LinkedResource(metadata.publisher_id) if metadata.publisher_id else None
        self._add_metadata_agents(manager, metadata)

        catalog = self._catalog_from_options(
            catalog_id=metadata.catalog_id,
            catalog_title=metadata.catalog_title,
            catalog_description=metadata.catalog_description,
            catalog_homepage=metadata.catalog_homepage,
            publisher=publisher_resource,
            dataset_id=metadata.dataset_uri,
            record_id=record_id,
        )
        if catalog is not None:
            manager.set_catalog(catalog)

        manager.set_dataset(self.mapper.dataset_from_metadata(metadata))
        if publisher_resource:
            manager._dcat_model.dataset.publisher = publisher_resource

        distribution = self.mapper.distribution_from_metadata(metadata)
        if metadata.checksum_uri:
            distribution.checksum = LinkedResource(metadata.checksum_uri)
        manager.add_distribution(distribution)

        checksum = self.mapper.checksum_from_metadata(metadata)
        if checksum is not None:
            manager._dcat_model.checksums.append(checksum)
        location = self.mapper.location_from_metadata(metadata)
        if location is not None:
            manager._dcat_model.locations.append(location)

        catalog_record = self._catalog_record_from_options(
            record_id=record_id,
            dataset_id=metadata.dataset_uri,
            title=metadata.title,
            issued=metadata.created_at,
            modified=metadata.modified_at,
        )
        if catalog_record is not None:
            manager.set_catalog_record(catalog_record)
        return manager, metadata

    @staticmethod
    def _apply_overrides(
        metadata: ExtractedMetadata,
        catalog_id: str | None,
        catalog_title: str | None,
        catalog_description: str | None,
        catalog_homepage: str | None,
        publisher_id: str | None,
        publisher_name: str | None,
        publisher_homepage: str | None,
        creator_id: str | None,
        creator_name: str | None,
        creator_homepage: str | None,
        title: str | None,
        description: str | None,
        license_uri: str | None,
        access_rights_uri: str | None,
        source_uri: str | None,
        documentation_uris: list[str] | None,
        theme_uris: list[str] | None,
        spatial_uris: list[str] | None,
        language_uris: list[str] | None,
        keywords: list[str] | None,
        frequency_uri: str | None,
    ) -> None:
        for field_name, value in [
            ("catalog_id", catalog_id),
            ("catalog_title", catalog_title),
            ("catalog_description", catalog_description),
            ("catalog_homepage", catalog_homepage),
            ("publisher_id", publisher_id),
            ("publisher_name", publisher_name),
            ("publisher_homepage", publisher_homepage),
            ("creator_id", creator_id),
            ("creator_name", creator_name),
            ("creator_homepage", creator_homepage),
            ("title", title),
            ("description", description),
            ("license_uri", license_uri),
            ("access_rights_uri", access_rights_uri),
            ("source_uri", source_uri),
            ("frequency_uri", frequency_uri),
        ]:
            if value:
                setattr(metadata, field_name, value)
        MetadataGenerationPipeline._extend_unique(metadata.documentation_uris, documentation_uris)
        MetadataGenerationPipeline._extend_unique(metadata.theme_uris, theme_uris)
        MetadataGenerationPipeline._extend_unique(metadata.spatial_uris, spatial_uris)
        MetadataGenerationPipeline._extend_unique(metadata.detected_languages, language_uris)
        MetadataGenerationPipeline._extend_unique(metadata.keywords, keywords)

    @staticmethod
    def _extend_unique(values: list[str], new_values: list[str] | None) -> None:
        if not new_values:
            return
        for value in new_values:
            if value and value not in values:
                values.append(value)

    @staticmethod
    def _add_metadata_agents(manager: DCATManager, metadata: ExtractedMetadata) -> None:
        if metadata.publisher_id and metadata.publisher_name:
            manager.add_agent(
                FOAFAgent(
                    node_id=metadata.publisher_id,
                    name=LiteralValue(metadata.publisher_name, language="es"),
                    homepage=LinkedResource(metadata.publisher_homepage)
                    if metadata.publisher_homepage
                    else None,
                )
            )
        if metadata.creator_id and metadata.creator_name and metadata.creator_id != metadata.publisher_id:
            manager.add_agent(
                FOAFAgent(
                    node_id=metadata.creator_id,
                    name=LiteralValue(metadata.creator_name, language="es"),
                    homepage=LinkedResource(metadata.creator_homepage)
                    if metadata.creator_homepage
                    else None,
                )
            )

    def generate_jsonld(
        self,
        file_path: str | Path,
        dataset_url: str | None = None,
    ) -> dict:
        manager, _ = self.build_manager(file_path, dataset_url)
        return manager.generate_jsonld()

    def _provider_for(self, file_path: Path) -> FileMetadataProvider:
        for provider in self.providers:
            if provider.can_handle(file_path):
                return provider
        return self.providers[-1]

    @staticmethod
    def _title_from_dataset_url(dataset_url: str) -> str | None:
        parts = [part for part in urlparse(dataset_url).path.split("/") if part]
        for index, part in enumerate(parts):
            if part.lower() in {"featureserver", "mapserver"} and index > 0:
                return unquote(parts[index - 1]).replace("_", " ").strip()
        return None

    @staticmethod
    def _catalog_from_options(
        catalog_id: str | None,
        catalog_title: str | None,
        catalog_description: str | None,
        catalog_homepage: str | None,
        publisher: LinkedResource | None,
        dataset_id: str | None,
        record_id: str | None,
    ) -> DCATCatalog | None:
        if not any([catalog_id, catalog_title, catalog_description, catalog_homepage, publisher]):
            return None

        catalog = DCATCatalog(
            node_id=catalog_id,
            title=LiteralValue(catalog_title, language="es") if catalog_title else None,
            description=LiteralValue(catalog_description, language="es")
            if catalog_description
            else None,
            publisher=publisher,
            homepage=LinkedResource(catalog_homepage) if catalog_homepage else None,
        )
        if dataset_id:
            catalog.datasets.append(LinkedResource(dataset_id))
        if record_id:
            catalog.records.append(LinkedResource(record_id))
        catalog.language.append(
            LinkedResource("http://publications.europa.eu/resource/authority/language/SPA")
        )
        catalog.themes.append(
            LinkedResource("http://publications.europa.eu/resource/authority/data-theme")
        )
        return catalog

    @staticmethod
    def _catalog_record_from_options(
        record_id: str | None,
        dataset_id: str | None,
        title: str | None,
        issued: str | None,
        modified: str | None,
    ) -> DCATCatalogRecord | None:
        if not record_id:
            return None

        from src.utilities.utils import date_literal

        return DCATCatalogRecord(
            node_id=record_id,
            primary_topic=LinkedResource(dataset_id) if dataset_id else None,
            title=LiteralValue(
                f"Registro DCAT-AP del dataset {title}" if title else "Registro DCAT-AP",
                language="es",
            ),
            conforms_to=[
                LinkedResource("https://semiceu.github.io/DCAT-AP/releases/3.0.1/")
            ],
            issued=date_literal(issued),
            modified=date_literal(modified),
        )
