from pathlib import Path
from datetime import datetime
import json
import re

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider
from src.utilities.constants import DATE_FIELD_HINTS, LANGUAGE_FIELD_HINTS


class JSONMetadataProvider(FileMetadataProvider):
    """
    Extracts structural metadata from JSON, JSON Lines, NDJSON and GeoJSON.
    """

    _EXTENSIONS = {".json", ".jsonl", ".ndjson", ".geojson"}

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in self._EXTENSIONS

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        if file_path.suffix.lower() in {".jsonl", ".ndjson"}:
            records = self._read_json_lines(file_path)
            data = records
        else:
            data = json.loads(file_path.read_text(encoding="utf-8-sig"))

        self._extract_from_data(metadata, data)
        self._add_json_evidence(metadata)
        return metadata

    @staticmethod
    def _read_json_lines(file_path: Path) -> list[dict]:
        rows = []
        with file_path.open("r", encoding="utf-8-sig") as file:
            for line in file:
                if line.strip():
                    rows.append(json.loads(line))
        return rows

    def _extract_from_data(self, metadata: ExtractedMetadata, data) -> None:
        if self._is_arcgis_feature_set(data):
            self._extract_arcgis_feature_set(metadata, data)
            return

        records = self._records_from_data(data)
        if isinstance(records, list):
            metadata.record_count = len(records)
            first_record = records[0] if records else {}
            if isinstance(first_record, dict):
                properties = first_record.get("properties")
                metadata.columns = list(properties.keys()) if isinstance(properties, dict) else list(first_record.keys())
                metadata.column_count = len(metadata.columns)

        if isinstance(data, dict):
            metadata.root_element = "json"
            if data.get("type") == "FeatureCollection":
                metadata.dataset_kind = "geojson"
                metadata.geometry_type = self._geojson_geometry_type(data)
                metadata.spatial_fields = ["geometry"]

        metadata.date_fields = [
            field
            for field in metadata.columns
            if any(hint in field.lower() for hint in DATE_FIELD_HINTS)
        ]
        self._extract_temporal_range(metadata, records)
        metadata.detected_languages = self._languages_from_json(data)

    @staticmethod
    def _records_from_data(data) -> list | None:
        if isinstance(data, list):
            return data
        if not isinstance(data, dict):
            return None
        for key in ["features", "data", "records", "results", "observations", "values"]:
            value = data.get(key)
            if isinstance(value, list):
                return value
        return None

    @staticmethod
    def _is_arcgis_feature_set(data) -> bool:
        return (
            isinstance(data, dict)
            and isinstance(data.get("fields"), list)
            and isinstance(data.get("features"), list)
        )

    def _extract_arcgis_feature_set(self, metadata: ExtractedMetadata, data: dict) -> None:
        fields = data.get("fields", [])
        features = data.get("features", [])
        aliases = [
            field.get("alias") or field.get("name")
            for field in fields
            if isinstance(field, dict) and (field.get("alias") or field.get("name"))
        ]
        names = [
            field.get("name")
            for field in fields
            if isinstance(field, dict) and field.get("name")
        ]

        metadata.dataset_kind = "arcgis_feature_set"
        metadata.columns = names
        metadata.column_count = len(names)
        metadata.record_count = len(features)
        metadata.geometry_type = data.get("geometryType")
        metadata.spatial_fields = [metadata.geometry_type] if metadata.geometry_type else []
        metadata.extra["field_aliases"] = aliases
        metadata.extra["spatial_reference"] = data.get("spatialReference")
        metadata.extra["object_id_field"] = data.get("objectIdFieldName")
        metadata.date_fields = [
            field.get("name")
            for field in fields
            if isinstance(field, dict)
            and (
                field.get("type") == "esriFieldTypeDate"
                or any(hint in str(field.get("name", "")).lower() for hint in DATE_FIELD_HINTS)
                or any(hint in str(field.get("alias", "")).lower() for hint in DATE_FIELD_HINTS)
            )
        ]

        searchable_text = " ".join(
            [metadata.file_name, *names, *aliases]
        ).lower()
        if self._has_spanish_signal(searchable_text):
            language = self.vocabulary_matcher.language_uri("es")
            if language:
                metadata.detected_languages = [language]
        if self._has_spain_signal(searchable_text):
            country = self.vocabulary_matcher.country_uri("España")
            if country:
                metadata.spatial_uris = [country]
        if self._has_weather_signal(searchable_text):
            theme = self.vocabulary_matcher.dataset_theme_uri("ENVI")
            if theme:
                metadata.theme_uris = [theme]
            metadata.keywords = ["AEMET", "meteorología", "predicción diaria", "municipios"]

        metadata.title = self._title_from_file_name(metadata.file_name)
        metadata.extra["technical_summary"] = (
            f"Dataset JSON de ArcGIS FeatureServer con {metadata.record_count} registros, "
            f"{metadata.column_count} campos y geometría {metadata.geometry_type}."
        )

    @staticmethod
    def _has_spanish_signal(text: str) -> bool:
        return bool(re.search(r"(^|[-_\\s])es($|[-_\\s.])", text)) or any(
            word in text for word in ["municipio", "provincia", "predicción", "meteorológica"]
        )

    @staticmethod
    def _has_spain_signal(text: str) -> bool:
        return any(word in text for word in ["españa", "espana", "aemet", "municipio", "provincia"])

    @staticmethod
    def _has_weather_signal(text: str) -> bool:
        return any(word in text for word in ["aemet", "weather", "meteorolog", "climatolog"])

    @staticmethod
    def _title_from_file_name(file_name: str) -> str:
        title = Path(file_name).stem.replace("-", " ").replace("_", " ")
        return " ".join(word.upper() if word.lower() == "aemet" else word for word in title.split()).strip()

    @staticmethod
    def _geojson_geometry_type(data: dict) -> str | None:
        features = data.get("features")
        if not isinstance(features, list) or not features:
            return None
        geometry = features[0].get("geometry") if isinstance(features[0], dict) else None
        if isinstance(geometry, dict):
            return geometry.get("type")
        return None

    @staticmethod
    def _extract_temporal_range(metadata: ExtractedMetadata, records: list | None) -> None:
        if not metadata.date_fields or not isinstance(records, list):
            return
        values = []
        date_field_set = set(metadata.date_fields)
        for record in records[:1000]:
            if not isinstance(record, dict):
                continue
            properties = record.get("properties") if isinstance(record.get("properties"), dict) else record
            for field in date_field_set:
                parsed = JSONMetadataProvider._parse_date(properties.get(field))
                if parsed is not None:
                    values.append(parsed)
        if values:
            metadata.temporal_start = min(values).isoformat()
            metadata.temporal_end = max(values).isoformat()

    @staticmethod
    def _parse_date(value) -> datetime | None:
        if value is None:
            return None
        text = str(value).strip()
        if not text:
            return None
        if text.endswith("Z"):
            text = text[:-1] + "+00:00"
        try:
            return datetime.fromisoformat(text)
        except ValueError:
            pass
        for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%Y%m%d"):
            try:
                return datetime.strptime(text, fmt)
            except ValueError:
                continue
        return None

    def _languages_from_json(self, data) -> list[str]:
        detected = set()

        def visit(value):
            if isinstance(value, dict):
                for key, item in value.items():
                    if key.lower() in LANGUAGE_FIELD_HINTS and isinstance(item, str):
                        uri = self.vocabulary_matcher.language_uri(item)
                        if uri:
                            detected.add(uri)
                    visit(item)
            elif isinstance(value, list):
                for item in value[:100]:
                    visit(item)

        visit(data)
        return sorted(detected)

    @staticmethod
    def _add_json_evidence(metadata: ExtractedMetadata) -> None:
        for field_name, value in [
            ("json.record_count", metadata.record_count),
            ("json.fields", metadata.columns),
            ("json.field_aliases", metadata.extra.get("field_aliases")),
            ("json.geometry_type", metadata.geometry_type),
            ("DCATDataset.spatial", metadata.spatial_fields),
            ("DCATDataset.spatial", metadata.spatial_uris),
            ("DCATDataset.temporal", metadata.date_fields),
            ("DCATDataset.temporal.start", metadata.temporal_start),
            ("DCATDataset.temporal.end", metadata.temporal_end),
            ("DCATDataset.language", metadata.detected_languages),
            ("DCATDataset.theme", metadata.theme_uris),
            ("DCATDataset.keyword", metadata.keywords),
            ("DCATDataset.title", metadata.title),
            ("metadata.technical_summary", metadata.extra.get("technical_summary")),
        ]:
            if value:
                metadata.add_evidence(
                    field_name,
                    value,
                    str(metadata.file_path),
                    0.9,
                    "json_structure_scan",
                )
