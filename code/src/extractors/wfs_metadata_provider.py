from pathlib import Path
import xml.etree.ElementTree as ET

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider


class WFSMetadataProvider(FileMetadataProvider):
    """
    Extracts deterministic metadata from WFS/GML FeatureCollection files.
    """

    _NS = {
        "wfs": "http://www.opengis.net/wfs/2.0",
        "gml": "http://www.opengis.net/gml/3.2",
    }

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() == ".wfs"

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        tree = ET.parse(file_path)
        root = tree.getroot()

        metadata.dataset_kind = "wfs"
        metadata.root_element = self._strip_namespace(root.tag)
        metadata.record_count = self._int_or_none(root.attrib.get("numberReturned"))
        metadata.modified_at = root.attrib.get("timeStamp") or metadata.modified_at
        metadata.extra["number_matched"] = self._int_or_none(root.attrib.get("numberMatched"))
        metadata.extra["schema_location"] = root.attrib.get(
            "{http://www.w3.org/2001/XMLSchema-instance}schemaLocation"
        )

        envelope = root.find(".//gml:Envelope", self._NS)
        if envelope is not None:
            metadata.coordinate_reference_system = envelope.attrib.get("srsName")
            metadata.bbox = self._bbox_from_envelope(envelope)
            crs_uri = self._crs_uri(metadata.coordinate_reference_system)
            if crs_uri:
                metadata.conforms_to_uris.append(crs_uri)
        metadata.conforms_to_uris.append("http://schemas.opengis.net/wfs/2.0/wfs.xsd")

        feature_names = self._feature_names(root)
        metadata.columns = feature_names
        metadata.column_count = len(feature_names)
        metadata.geometry_type = self._geometry_type(root)
        metadata.spatial_fields = [metadata.geometry_type] if metadata.geometry_type else []

        self._add_domain_signals(metadata)
        self._add_wfs_evidence(metadata)
        return metadata

    @staticmethod
    def _strip_namespace(tag: str) -> str:
        return tag.rsplit("}", 1)[-1] if "}" in tag else tag

    @staticmethod
    def _int_or_none(value: str | None) -> int | None:
        if value is None:
            return None
        try:
            return int(value)
        except ValueError:
            return None

    def _bbox_from_envelope(self, envelope: ET.Element) -> tuple[float, float, float, float] | None:
        lower = envelope.find("gml:lowerCorner", self._NS)
        upper = envelope.find("gml:upperCorner", self._NS)
        if lower is None or upper is None or lower.text is None or upper.text is None:
            return None
        lower_values = [float(value) for value in lower.text.split()]
        upper_values = [float(value) for value in upper.text.split()]
        if len(lower_values) != 2 or len(upper_values) != 2:
            return None
        return (lower_values[1], lower_values[0], upper_values[1], upper_values[0])

    @staticmethod
    def _crs_uri(value: str | None) -> str | None:
        if value is None:
            return None
        if "EPSG::" in value:
            return f"http://www.opengis.net/def/crs/EPSG/0/{value.rsplit('::', 1)[-1]}"
        return None

    @staticmethod
    def _feature_names(root: ET.Element) -> list[str]:
        names = []
        for child in root:
            if child.tag.endswith("member") and len(child):
                feature_name = child[0].tag.rsplit("}", 1)[-1]
                if feature_name not in names:
                    names.append(feature_name)
        return names

    @staticmethod
    def _geometry_type(root: ET.Element) -> str | None:
        for element in root.iter():
            name = element.tag.rsplit("}", 1)[-1]
            if name in {"Point", "LineString", "Polygon", "MultiCurve", "MultiSurface"}:
                return name
        return None

    def _add_domain_signals(self, metadata: ExtractedMetadata) -> None:
        text = " ".join(
            [
                metadata.file_name,
                metadata.root_element or "",
                " ".join(metadata.columns),
                metadata.extra.get("schema_location") or "",
            ]
        ).lower()

        if any(signal in text for signal in ["railway", "railwaylink", "adif"]):
            theme = self.vocabulary_matcher.dataset_theme_uri("TRAN")
            if theme:
                metadata.theme_uris = [theme]
            metadata.keywords = ["WFS", "GML", "INSPIRE", "ferrocarril", "red ferroviaria"]

        if any(signal in text for signal in ["adif", "es.adif", "spain", "españa"]):
            country = self.vocabulary_matcher.country_uri("España")
            if country:
                metadata.spatial_uris = [country]

        metadata.title = self._title_from_file_name(metadata.file_name)

    @staticmethod
    def _title_from_file_name(file_name: str) -> str:
        stem = Path(file_name).stem.replace("-", " ").replace("_", " ")
        replacements = {"adif": "ADIF", "wfs": "WFS"}
        words = [replacements.get(word.lower(), word) for word in stem.split()]
        return " ".join(words).strip()

    @staticmethod
    def _add_wfs_evidence(metadata: ExtractedMetadata) -> None:
        evidence_values = [
            ("wfs.root_element", metadata.root_element),
            ("wfs.record_count", metadata.record_count),
            ("wfs.number_matched", metadata.extra.get("number_matched")),
            ("wfs.schema_location", metadata.extra.get("schema_location")),
            ("wfs.feature_names", metadata.columns),
            ("wfs.geometry_type", metadata.geometry_type),
            ("wfs.bbox", metadata.bbox),
            ("wfs.crs", metadata.coordinate_reference_system),
            ("dct:conformsTo", metadata.conforms_to_uris),
            ("DCATDataset.spatial", metadata.spatial_uris),
            ("DCATDataset.theme", metadata.theme_uris),
            ("DCATDataset.keyword", metadata.keywords),
        ]
        for field_name, value in evidence_values:
            if value:
                metadata.add_evidence(
                    field_name,
                    value,
                    str(metadata.file_path),
                    0.95,
                    "wfs_gml_feature_collection_scan",
                )
