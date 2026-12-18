import json
from pathlib import Path

from src.utilities.constants import CONTROLLED_VOCABULARIES_PATH


class VocabularyMatcher:
    """
    Deterministic matcher for values that can be mapped to closed vocabularies.
    """

    _FILE_TYPE_CODES = {
        ".csv": "CSV",
        ".tsv": "TSV",
        ".txt": "TXT",
        ".json": "JSON",
        ".jsonl": "JSON",
        ".ndjson": "JSON",
        ".geojson": "GEOJSON",
        ".xml": "XML",
        ".wfs": "GML",
        ".xlsx": "XLSX",
        ".xlsm": "XLSX",
        ".xls": "XLS",
        ".ods": "ODS",
        ".parquet": "PARQUET",
        ".nc": "NETCDF",
        ".netcdf": "NETCDF",
        ".zip": "ZIP",
        ".gz": "GZIP",
        ".gzip": "GZIP",
        ".bz2": "BZIP2",
        ".xz": "XZ",
        ".7z": "7Z",
    }

    _MEDIA_TYPES = {
        ".csv": "text/csv",
        ".tsv": "text/tab-separated-values",
        ".txt": "text/plain",
        ".json": "application/json",
        ".jsonl": "application/x-ndjson",
        ".ndjson": "application/x-ndjson",
        ".geojson": "application/geo+json",
        ".xml": "application/xml",
        ".wfs": "application/gml+xml",
        ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        ".xlsm": "application/vnd.ms-excel.sheet.macroEnabled.12",
        ".xls": "application/vnd.ms-excel",
        ".ods": "application/vnd.oasis.opendocument.spreadsheet",
        ".parquet": "application/vnd.apache.parquet",
        ".nc": "application/x-netcdf",
        ".netcdf": "application/x-netcdf",
        ".zip": "application/zip",
        ".gz": "application/gzip",
        ".gzip": "application/gzip",
        ".bz2": "application/x-bzip2",
        ".xz": "application/x-xz",
        ".7z": "application/x-7z-compressed",
    }

    _LANGUAGE_CODES = {
        "es": "SPA",
        "spa": "SPA",
        "en": "ENG",
        "eng": "ENG",
        "fr": "FRA",
        "fra": "FRA",
        "fre": "FRA",
        "de": "DEU",
        "deu": "DEU",
        "ger": "DEU",
        "it": "ITA",
        "ita": "ITA",
        "pt": "POR",
        "por": "POR",
        "ca": "CAT",
        "cat": "CAT",
        "eu": "BAQ",
        "eus": "BAQ",
        "baq": "BAQ",
        "gl": "GLG",
        "glg": "GLG",
    }

    _DATASET_TYPE_BY_KIND = {
        "tabular": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "text": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "delimited_text": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "json": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "json_lines": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "geojson": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "arcgis_feature_set": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "xml": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "wfs": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "spreadsheet": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "columnar": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "shapefile_archive": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
        "netcdf": "http://publications.europa.eu/resource/authority/dataset-type/DATASET",
    }

    _COUNTRY_CODES = {
        "spain": "ESP",
        "españa": "ESP",
        "espana": "ESP",
    }

    def __init__(self, vocabularies_path: str | Path | None = None):
        path = Path(vocabularies_path or CONTROLLED_VOCABULARIES_PATH)
        self.vocabularies = json.loads(path.read_text(encoding="utf-8"))

    def file_type_uri(self, extension: str) -> str | None:
        code = self._FILE_TYPE_CODES.get(extension.lower())
        if code is None:
            return None
        return self._resource_uri("file_type", code)

    def media_type_uri(self, extension: str, mime_type: str | None = None) -> str | None:
        media_type = self._MEDIA_TYPES.get(extension.lower()) or mime_type
        if media_type is None:
            return None
        return f"https://www.iana.org/assignments/media-types/{media_type}"

    def compression_uri(self, extension: str) -> str | None:
        if extension.lower() not in {".gz", ".gzip", ".bz2", ".xz", ".zip", ".7z"}:
            return None
        return self.media_type_uri(extension)

    def packaging_uri(self, extension: str) -> str | None:
        if extension.lower() not in {".zip", ".7z", ".rar"}:
            return None
        return self.media_type_uri(extension)

    def language_uri(self, value: str) -> str | None:
        code = self._LANGUAGE_CODES.get(value.strip().lower().replace("_", "-").split("-")[0])
        if code is None:
            return None
        return self._resource_uri("language", code)

    def dataset_type_uri(self, dataset_kind: str) -> str | None:
        return self._DATASET_TYPE_BY_KIND.get(dataset_kind)

    def dataset_theme_uri(self, code: str) -> str | None:
        values = self.vocabularies.get("dataset_theme", {}).get("values", {})
        return values.get(code)

    def access_rights_uri(self, code: str) -> str | None:
        values = self.vocabularies.get("access_rights", {}).get("values", {})
        return values.get(code)

    def frequency_uri(self, code: str) -> str | None:
        return self._resource_uri("frequency", code)

    def country_uri(self, value: str) -> str | None:
        code = self._COUNTRY_CODES.get(value.strip().lower())
        if code is None:
            return None
        return self._resource_uri("spatial_country", code)

    def _resource_uri(self, vocabulary_name: str, code: str) -> str | None:
        vocabulary = self.vocabularies.get(vocabulary_name)
        if vocabulary is None:
            return None

        values = vocabulary.get("values", {})
        if code in values:
            return values[code]

        base_uri = vocabulary.get("uri")
        if base_uri is None:
            return None
        return f"{base_uri.rstrip('/')}/{code}"
