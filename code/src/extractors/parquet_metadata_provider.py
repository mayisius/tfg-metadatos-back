from pathlib import Path

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider


class ParquetMetadataProvider(FileMetadataProvider):
    """
    Validates Parquet container magic bytes without optional parquet libraries.
    """

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() == ".parquet"

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        metadata.extra["parquet_magic_valid"] = self._has_parquet_magic(file_path)
        metadata.add_evidence(
            "parquet.magic",
            metadata.extra["parquet_magic_valid"],
            str(file_path),
            0.95,
            "parquet_magic_bytes",
        )
        return metadata

    @staticmethod
    def _has_parquet_magic(file_path: Path) -> bool:
        if file_path.stat().st_size < 8:
            return False
        with file_path.open("rb") as file:
            header = file.read(4)
            file.seek(-4, 2)
            footer = file.read(4)
        return header == b"PAR1" and footer == b"PAR1"
