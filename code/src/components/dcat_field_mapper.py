from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.data_models.dcat.dcat_dataset_model import DCATDataset
from src.data_models.dcat.dcat_distribution_model import DCATDistribution
from src.data_models.dcat.dcat_model import DCATChecksum, DCATGeometry, DCATLocation
from src.data_models.dcat.linked_resource_model import LinkedResource
from src.data_models.dcat.literal_value_model import LiteralValue
from src.data_models.dcat.period_of_time_model import PeriodOfTime
from src.utilities.utils import date_literal


class DCATFieldMapper:
    """
    Maps deterministic extracted metadata to existing DCAT dataclasses.
    """

    def dataset_from_metadata(self, metadata: ExtractedMetadata) -> DCATDataset:
        dataset = DCATDataset()
        dataset.node_id = metadata.dataset_uri
        dataset.identifier = metadata.file_name
        if metadata.title:
            dataset.title = LiteralValue(metadata.title, language="es")
        if metadata.description:
            dataset.description = LiteralValue(metadata.description, language="es")
        dataset.modified = date_literal(metadata.modified_at)
        dataset.issued = date_literal(metadata.created_at)
        if metadata.license_uri:
            dataset.license = LinkedResource(metadata.license_uri)
        if metadata.access_rights_uri:
            dataset.access_rights = LinkedResource(metadata.access_rights_uri)
        if metadata.publisher_id:
            dataset.publisher = LinkedResource(metadata.publisher_id)
        if metadata.creator_id:
            dataset.creators.append(LinkedResource(metadata.creator_id))
        if metadata.source_uri:
            dataset.source = LinkedResource(metadata.source_uri)
        if metadata.frequency_uri:
            dataset.frequency = LinkedResource(metadata.frequency_uri)
        for documentation_uri in metadata.documentation_uris:
            dataset.documentation.append(LinkedResource(documentation_uri))

        if metadata.dataset_type_uri:
            dataset.dataset_type.append(LinkedResource(metadata.dataset_type_uri))
        for language in metadata.detected_languages:
            dataset.language.append(LinkedResource(language))
        for keyword in metadata.keywords:
            dataset.keywords.append(LiteralValue(keyword, language="es"))
        for theme in metadata.theme_uris:
            dataset.themes.append(LinkedResource(theme))
        for spatial in metadata.spatial_uris:
            dataset.spatial.append(LinkedResource(spatial))
        if metadata.location_uri and metadata.bbox:
            dataset.spatial.append(LinkedResource(metadata.location_uri))
        if metadata.temporal_start or metadata.temporal_end:
            dataset.temporal.append(
                PeriodOfTime(
                    start_date=date_literal(metadata.temporal_start),
                    end_date=date_literal(metadata.temporal_end),
                )
            )
        for uri in metadata.conforms_to_uris:
            dataset.conforms_to.append(LinkedResource(uri))
        return dataset

    def distribution_from_metadata(self, metadata: ExtractedMetadata) -> DCATDistribution:
        distribution = DCATDistribution()
        distribution.node_id = metadata.distribution_uri
        distribution.title = LiteralValue(metadata.file_name, language=None)
        if metadata.distribution_description:
            distribution.description = LiteralValue(metadata.distribution_description, language="es")
        distribution.byte_size = metadata.file_size_bytes
        distribution.modified = date_literal(metadata.modified_at)
        distribution.issued = date_literal(metadata.created_at)
        if metadata.license_uri:
            distribution.license = LinkedResource(metadata.license_uri)

        if metadata.access_uri:
            distribution.access_url = LinkedResource(metadata.access_uri)
            distribution.download_urls.append(LinkedResource(metadata.access_uri))
        if metadata.format_uri:
            distribution.format = LinkedResource(metadata.format_uri)
        if metadata.media_type_uri:
            distribution.media_type = LinkedResource(metadata.media_type_uri)
        if metadata.compress_format_uri:
            distribution.compress_format = LinkedResource(metadata.compress_format_uri)
        if metadata.packaging_format_uri:
            distribution.packaging_format = LinkedResource(metadata.packaging_format_uri)
        for language in metadata.detected_languages:
            distribution.language.append(LinkedResource(language))
        for uri in metadata.conforms_to_uris:
            distribution.conforms_to.append(LinkedResource(uri))
        return distribution

    def checksum_from_metadata(self, metadata: ExtractedMetadata) -> DCATChecksum | None:
        if metadata.checksum_sha256 is None:
            return None
        return DCATChecksum(
            node_id=metadata.checksum_uri,
            algorithm=LinkedResource("http://spdx.org/rdf/terms#checksumAlgorithm_sha256"),
            checksum_value=LiteralValue(metadata.checksum_sha256, language=None),
        )

    def location_from_metadata(self, metadata: ExtractedMetadata) -> DCATLocation | None:
        if metadata.location_uri is None or metadata.bbox is None:
            return None
        xmin, ymin, xmax, ymax = metadata.bbox
        bbox_wkt = (
            f"POLYGON(({xmin} {ymin}, {xmax} {ymin}, {xmax} {ymax}, "
            f"{xmin} {ymax}, {xmin} {ymin}))"
        )
        return DCATLocation(
            node_id=metadata.location_uri,
            bbox=DCATGeometry(
                value=bbox_wkt,
                datatype="http://www.opengis.net/ont/geosparql#wktLiteral",
            ),
        )
