from pathlib import Path
import zipfile

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider


class ArchiveMetadataProvider(FileMetadataProvider):
    """
    Extracts deterministic metadata from ZIP archives.
    """

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() == ".zip"

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        with zipfile.ZipFile(file_path) as archive:
            metadata.archive_members = [
                member.filename
                for member in archive.infolist()
                if not member.is_dir()
            ]
        metadata.add_evidence(
            "archive.members",
            metadata.archive_members,
            str(file_path),
            0.95,
            "zip_central_directory",
        )
        return metadata
