from pathlib import Path

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider


class GenericMetadataProvider(FileMetadataProvider):
    """
    Fallback provider for unknown or binary files.
    """

    def can_handle(self, file_path: Path) -> bool:
        return file_path.is_file()

    def extract(self, file_path: Path) -> ExtractedMetadata:
        return self._base_metadata(file_path)
