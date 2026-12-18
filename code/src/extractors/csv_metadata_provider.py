from pathlib import Path
import csv

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider
from src.utilities.constants import (
    DATE_FIELD_HINTS,
    LANGUAGE_FIELD_HINTS,
    LATITUDE_FIELD_HINTS,
    LONGITUDE_FIELD_HINTS,
)


class CSVMetadataProvider(FileMetadataProvider):
    """
    Extracts reliable structural metadata from CSV and TSV files.
    """

    _EXTENSIONS = {".csv", ".tsv"}

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in self._EXTENSIONS

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        dialect = self._detect_dialect(file_path)
        metadata.extra["delimiter"] = dialect.delimiter

        with file_path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file, dialect)
            first_row = next(reader, [])
            sample_rows = [row for _, row in zip(range(100), reader)]

        if first_row:
            metadata.columns = [value.strip() for value in first_row]
            metadata.column_count = len(metadata.columns)
            metadata.row_count = self._count_rows(file_path, dialect) - 1
            metadata.date_fields = self._field_matches(metadata.columns, DATE_FIELD_HINTS)
            metadata.spatial_fields = self._spatial_fields(metadata.columns)
            metadata.detected_languages = self._languages_from_rows(metadata.columns, sample_rows)

        self._add_tabular_evidence(metadata)
        return metadata

    @staticmethod
    def _detect_dialect(file_path: Path) -> csv.Dialect:
        with file_path.open("r", encoding="utf-8-sig", newline="") as file:
            sample = file.read(8192)
        try:
            return csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            return csv.get_dialect("excel-tab" if file_path.suffix.lower() == ".tsv" else "excel")

    @staticmethod
    def _count_rows(file_path: Path, dialect: csv.Dialect) -> int:
        with file_path.open("r", encoding="utf-8-sig", newline="") as file:
            return sum(1 for _ in csv.reader(file, dialect))

    @staticmethod
    def _field_matches(columns: list[str], hints: set[str]) -> list[str]:
        return [
            column
            for column in columns
            if column.strip().lower().replace("-", "_") in hints
            or any(hint in column.strip().lower() for hint in hints)
        ]

    @staticmethod
    def _spatial_fields(columns: list[str]) -> list[str]:
        normalized = {column.strip().lower(): column for column in columns}
        lat_fields = [
            original for key, original in normalized.items() if key in LATITUDE_FIELD_HINTS
        ]
        lon_fields = [
            original for key, original in normalized.items() if key in LONGITUDE_FIELD_HINTS
        ]
        return lat_fields + lon_fields if lat_fields and lon_fields else []

    def _languages_from_rows(self, columns: list[str], rows: list[list[str]]) -> list[str]:
        language_indexes = [
            index
            for index, column in enumerate(columns)
            if column.strip().lower() in LANGUAGE_FIELD_HINTS
        ]
        detected = set()
        for row in rows:
            for index in language_indexes:
                if index < len(row):
                    uri = self.vocabulary_matcher.language_uri(row[index])
                    if uri:
                        detected.add(uri)
        return sorted(detected)

    @staticmethod
    def _add_tabular_evidence(metadata: ExtractedMetadata) -> None:
        for field_name, value in [
            ("tabular.row_count", metadata.row_count),
            ("tabular.column_count", metadata.column_count),
            ("tabular.columns", metadata.columns),
            ("DCATDataset.temporal", metadata.date_fields),
            ("DCATDataset.spatial", metadata.spatial_fields),
            ("DCATDataset.language", metadata.detected_languages),
        ]:
            if value:
                metadata.add_evidence(
                    field_name,
                    value,
                    str(metadata.file_path),
                    0.9,
                    "csv_header_and_sample_scan",
                )
