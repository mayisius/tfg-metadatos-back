from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from src.data_models.field_evidence_model import FieldEvidence


@dataclass
class ExtractedMetadata:
    """
    Format-neutral metadata extracted from a dataset file.
    """

    file_path: Path
    file_name: str
    extension: str
    dataset_kind: str
    mime_type: str | None = None
    file_size_bytes: int | None = None
    modified_at: str | None = None
    created_at: str | None = None
    row_count: int | None = None
    column_count: int | None = None
    columns: list[str] = field(default_factory=list)
    sheet_names: list[str] = field(default_factory=list)
    root_element: str | None = None
    namespaces: list[str] = field(default_factory=list)
    record_count: int | None = None
    detected_languages: list[str] = field(default_factory=list)
    date_fields: list[str] = field(default_factory=list)
    spatial_fields: list[str] = field(default_factory=list)
    geometry_type: str | None = None
    archive_members: list[str] = field(default_factory=list)
    checksum_sha256: str | None = None
    access_uri: str | None = None
    dataset_uri: str | None = None
    distribution_uri: str | None = None
    checksum_uri: str | None = None
    title: str | None = None
    description: str | None = None
    keywords: list[str] = field(default_factory=list)
    theme_uris: list[str] = field(default_factory=list)
    spatial_uris: list[str] = field(default_factory=list)
    license_uri: str | None = None
    access_rights_uri: str | None = None
    publisher_id: str | None = None
    publisher_name: str | None = None
    publisher_homepage: str | None = None
    creator_id: str | None = None
    creator_name: str | None = None
    creator_homepage: str | None = None
    catalog_id: str | None = None
    catalog_title: str | None = None
    catalog_description: str | None = None
    catalog_homepage: str | None = None
    source_uri: str | None = None
    documentation_uris: list[str] = field(default_factory=list)
    frequency_uri: str | None = None
    distribution_description: str | None = None
    bbox: tuple[float, float, float, float] | None = None
    coordinate_reference_system: str | None = None
    encoding: str | None = None
    temporal_start: str | None = None
    temporal_end: str | None = None
    location_uri: str | None = None
    conforms_to_uris: list[str] = field(default_factory=list)
    format_uri: str | None = None
    media_type_uri: str | None = None
    compress_format_uri: str | None = None
    packaging_format_uri: str | None = None
    dataset_type_uri: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)
    evidence: list[FieldEvidence] = field(default_factory=list)

    def add_evidence(
        self,
        field_name: str,
        value: Any,
        source: str,
        confidence: float,
        method: str,
    ) -> None:
        self.evidence.append(
            FieldEvidence(
                field_name=field_name,
                value=value,
                source=source,
                confidence=confidence,
                method=method,
            )
        )
