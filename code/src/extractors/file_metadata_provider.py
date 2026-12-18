from pathlib import Path
from abc import ABC, abstractmethod
import hashlib

from src.components.file_type_detector import FileTypeDetector
from src.components.vocabulary_matcher import VocabularyMatcher
from src.data_models.extracted_metadata_model import ExtractedMetadata


class FileMetadataProvider(ABC):
    """
    Base class for deterministic file metadata extractors.
    """

    def __init__(
        self,
        detector: FileTypeDetector | None = None,
        vocabulary_matcher: VocabularyMatcher | None = None,
    ):
        self.detector = detector or FileTypeDetector()
        self.vocabulary_matcher = vocabulary_matcher or VocabularyMatcher()

    @abstractmethod
    def can_handle(self, file_path: Path) -> bool:
        pass

    @abstractmethod
    def extract(self, file_path: Path) -> ExtractedMetadata:
        pass

    def _base_metadata(self, file_path: Path) -> ExtractedMetadata:
        info = self.detector.detect(file_path)
        stat = file_path.stat()
        metadata = ExtractedMetadata(
            file_path=file_path,
            file_name=file_path.name,
            extension=info.extension,
            dataset_kind=info.dataset_kind,
            mime_type=info.mime_type,
            file_size_bytes=stat.st_size,
            modified_at=self._timestamp(stat.st_mtime),
            created_at=self._timestamp(stat.st_ctime),
        )
        file_uri = file_path.resolve().as_uri()
        metadata.access_uri = file_uri
        metadata.dataset_uri = file_uri
        metadata.distribution_uri = f"{file_uri}#distribution"
        metadata.checksum_uri = f"{file_uri}#checksum-sha256"
        metadata.checksum_sha256 = self._sha256(file_path)
        metadata.format_uri = self.vocabulary_matcher.file_type_uri(info.extension)
        metadata.media_type_uri = self.vocabulary_matcher.media_type_uri(
            info.extension,
            info.mime_type,
        )
        metadata.compress_format_uri = self.vocabulary_matcher.compression_uri(info.extension)
        metadata.packaging_format_uri = self.vocabulary_matcher.packaging_uri(info.extension)
        metadata.dataset_type_uri = self.vocabulary_matcher.dataset_type_uri(info.dataset_kind)
        self._add_base_evidence(metadata)
        return metadata

    def _add_base_evidence(self, metadata: ExtractedMetadata) -> None:
        if metadata.file_size_bytes is not None:
            metadata.add_evidence(
                "DCATDistribution.byte_size",
                metadata.file_size_bytes,
                str(metadata.file_path),
                1.0,
                "filesystem_stat",
            )
        if metadata.access_uri:
            metadata.add_evidence(
                "DCATDistribution.access_url",
                metadata.access_uri,
                str(metadata.file_path),
                1.0,
                "local_file_uri",
            )
        if metadata.checksum_sha256:
            metadata.add_evidence(
                "DCATChecksum.checksum_value",
                metadata.checksum_sha256,
                str(metadata.file_path),
                1.0,
                "sha256_file_hash",
            )
        for field_name, value in [
            ("DCATDistribution.format", metadata.format_uri),
            ("DCATDistribution.media_type", metadata.media_type_uri),
            ("DCATDistribution.compress_format", metadata.compress_format_uri),
            ("DCATDistribution.packaging_format", metadata.packaging_format_uri),
            ("DCATDataset.dataset_type", metadata.dataset_type_uri),
        ]:
            if value:
                metadata.add_evidence(
                    field_name,
                    value,
                    metadata.extension,
                    0.95,
                    "extension_to_controlled_vocabulary",
                )

    @staticmethod
    def _timestamp(value: float) -> str:
        from datetime import datetime, timezone

        return datetime.fromtimestamp(value, timezone.utc).isoformat()

    @staticmethod
    def _sha256(file_path: Path) -> str:
        digest = hashlib.sha256()
        with file_path.open("rb") as file:
            for chunk in iter(lambda: file.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()
