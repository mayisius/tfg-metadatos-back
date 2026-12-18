from pathlib import Path
import csv
from datetime import datetime

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider
from src.utilities.constants import DATE_FIELD_HINTS


class TextMetadataProvider(FileMetadataProvider):
    """
    Extracts metadata from plain text files, including delimited tables saved as .txt.
    """

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() == ".txt"

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        sample = file_path.read_text(encoding="utf-8-sig", errors="replace")[:8192]
        dialect = self._detect_dialect(sample)
        if dialect is not None:
            self._extract_delimited_text(metadata, file_path, dialect)
        else:
            self._extract_plain_text(metadata, file_path)
        self._add_text_evidence(metadata)
        return metadata

    @staticmethod
    def _detect_dialect(sample: str) -> csv.Dialect | None:
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            return None
        first_lines = [line for line in sample.splitlines()[:5] if line.strip()]
        if len(first_lines) < 2:
            return None
        delimiter = dialect.delimiter
        counts = [line.count(delimiter) for line in first_lines]
        if min(counts) == 0 or len(set(counts)) > 1:
            return None
        return dialect

    def _extract_delimited_text(
        self,
        metadata: ExtractedMetadata,
        file_path: Path,
        dialect: csv.Dialect,
    ) -> None:
        metadata.dataset_kind = "delimited_text"
        metadata.extra["delimiter"] = dialect.delimiter
        with file_path.open("r", encoding="utf-8-sig", newline="", errors="replace") as file:
            reader = csv.reader(file, dialect)
            header = next(reader, [])
            sample_rows = [row for _, row in zip(range(100), reader)]
        metadata.columns = [column.strip() for column in header]
        metadata.column_count = len(metadata.columns)
        metadata.row_count = self._count_rows(file_path, dialect) - 1
        metadata.record_count = metadata.row_count
        metadata.date_fields = [
            column
            for column in metadata.columns
            if any(hint in column.lower() for hint in DATE_FIELD_HINTS)
        ]
        self._extract_temporal_range(metadata, sample_rows)
        self._detect_language_from_header(metadata)
        self._add_transport_airport_signals(metadata, sample_rows)

    @staticmethod
    def _count_rows(file_path: Path, dialect: csv.Dialect) -> int:
        with file_path.open("r", encoding="utf-8-sig", newline="", errors="replace") as file:
            return sum(1 for _ in csv.reader(file, dialect))

    def _extract_plain_text(self, metadata: ExtractedMetadata, file_path: Path) -> None:
        metadata.extra["line_count"] = sum(1 for _ in file_path.open("r", encoding="utf-8", errors="replace"))

    @staticmethod
    def _extract_temporal_range(
        metadata: ExtractedMetadata,
        sample_rows: list[list[str]],
    ) -> None:
        if not metadata.date_fields:
            return
        field_index = metadata.columns.index(metadata.date_fields[0])
        values = []
        for row in sample_rows:
            if field_index >= len(row):
                continue
            parsed = TextMetadataProvider._parse_date(row[field_index])
            if parsed is not None:
                values.append(parsed)
        if values:
            metadata.temporal_start = min(values).date().isoformat()
            metadata.temporal_end = max(values).date().isoformat()

    @staticmethod
    def _parse_date(value: str) -> datetime | None:
        for fmt in ("%d-%m-%Y %H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
            try:
                return datetime.strptime(value.strip(), fmt)
            except ValueError:
                continue
        return None

    def _detect_language_from_header(self, metadata: ExtractedMetadata) -> None:
        text = " ".join(metadata.columns + [metadata.file_name]).lower()
        if any(word in text for word in ["aeropuerto", "fecha", "salida", "asientos"]):
            language = self.vocabulary_matcher.language_uri("es")
            if language:
                metadata.detected_languages = [language]

    def _add_transport_airport_signals(
        self,
        metadata: ExtractedMetadata,
        sample_rows: list[list[str]],
    ) -> None:
        text = " ".join(metadata.columns + [metadata.file_name]).lower()
        if any(word in text for word in ["aeropuerto", "slots", "vuelo", "airline"]):
            theme = self.vocabulary_matcher.dataset_theme_uri("TRAN")
            if theme:
                metadata.theme_uris = [theme]
            metadata.keywords = ["aeropuertos", "slots", "vuelos", "aerolíneas"]
            metadata.title = self._title_from_file_name(metadata.file_name)
        if any("es" in value.lower() for row in sample_rows[:10] for value in row):
            country = self.vocabulary_matcher.country_uri("España")
            if country and "aeropuerto" in text:
                metadata.spatial_uris = [country]

    @staticmethod
    def _title_from_file_name(file_name: str) -> str:
        stem = Path(file_name).stem.replace("-", " ").replace("_", " ")
        replacements = {"aecfa": "AECFA", "nap": "NAP"}
        words = [replacements.get(word.lower(), word) for word in stem.split()]
        return " ".join(words).strip()

    @staticmethod
    def _add_text_evidence(metadata: ExtractedMetadata) -> None:
        evidence_values = [
            ("text.delimiter", metadata.extra.get("delimiter")),
            ("text.line_count", metadata.extra.get("line_count")),
            ("text.row_count", metadata.row_count),
            ("text.columns", metadata.columns),
            ("DCATDataset.temporal", metadata.date_fields),
            ("DCATDataset.temporal.start", metadata.temporal_start),
            ("DCATDataset.temporal.end", metadata.temporal_end),
            ("DCATDataset.language", metadata.detected_languages),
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
                    0.9,
                    "text_delimited_sample_scan",
                )
