from pathlib import Path
import re

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider


class NetCDFMetadataProvider(FileMetadataProvider):
    """
    Extracts reliable readable metadata from NetCDF classic and NetCDF4/HDF5 files.
    """

    _EXTENSIONS = {".nc", ".netcdf"}
    _KNOWN_VARIABLES = {
        "time",
        "longitude",
        "latitude",
        "depth",
        "salinity",
        "ssh",
        "temperature",
        "u",
        "v",
    }
    _OCEAN_SIGNALS = {
        "sea_water_salinity",
        "sea_water_potential_temperature",
        "sea_surface_height",
        "northward_sea_water_velocity",
        "eastward_sea_water_velocity",
        "salinity",
        "ssh",
        "temperature",
    }

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in self._EXTENSIONS

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        content = file_path.read_bytes()
        strings = self._readable_strings(content)

        metadata.dataset_kind = "netcdf"
        metadata.extra["netcdf_container"] = self._container_type(content)
        metadata.extra["conventions"] = self._value_after(strings, "Conventions")
        metadata.extra["organization"] = self._value_after(strings, "Org")
        metadata.columns = self._variables(strings)
        metadata.column_count = len(metadata.columns)
        metadata.spatial_fields = [
            value for value in ["longitude", "latitude"] if value in metadata.columns
        ]
        metadata.date_fields = ["time"] if "time" in metadata.columns else []

        self._add_domain_signals(metadata, strings)
        if metadata.extra.get("conventions"):
            metadata.conforms_to_uris.append(
                f"https://cfconventions.org/Data/cf-conventions/cf-conventions-{metadata.extra['conventions'].replace('CF-', '')}/cf-conventions.html"
            )
        self._add_netcdf_evidence(metadata)
        return metadata

    @staticmethod
    def _readable_strings(content: bytes) -> list[str]:
        matches = re.findall(rb"[\x20-\x7E]{3,}", content)
        return [match.decode("ascii", errors="ignore").strip() for match in matches]

    @staticmethod
    def _container_type(content: bytes) -> str:
        if content.startswith(b"\x89HDF\r\n\x1a\n"):
            return "NetCDF4/HDF5"
        if content.startswith(b"CDF"):
            return "NetCDF classic"
        return "NetCDF"

    @staticmethod
    def _value_after(strings: list[str], key: str) -> str | None:
        for index, value in enumerate(strings):
            if value == key and index + 1 < len(strings):
                return strings[index + 1]
        return None

    def _variables(self, strings: list[str]) -> list[str]:
        found = []
        for value in strings:
            for token in re.split(r"[^A-Za-z0-9_]+", value):
                if token in self._KNOWN_VARIABLES and token not in found:
                    found.append(token)
        return found

    def _add_domain_signals(self, metadata: ExtractedMetadata, strings: list[str]) -> None:
        text = " ".join(strings + [metadata.file_name]).lower()
        if any(signal in text for signal in self._OCEAN_SIGNALS):
            theme = self.vocabulary_matcher.dataset_theme_uri("ENVI")
            if theme:
                metadata.theme_uris = [theme]
            metadata.keywords = [
                "NetCDF",
                "oceanografía",
                "temperatura",
                "salinidad",
                "nivel del mar",
            ]

        metadata.title = self._title_from_file_name(metadata.file_name)

    @staticmethod
    def _title_from_file_name(file_name: str) -> str:
        stem = Path(file_name).stem.replace("-", " ").replace("_", " ")
        return " ".join(stem.split()).strip()

    @staticmethod
    def _add_netcdf_evidence(metadata: ExtractedMetadata) -> None:
        evidence_values = [
            ("metadata.netcdf_container", metadata.extra.get("netcdf_container")),
            ("metadata.conventions", metadata.extra.get("conventions")),
            ("metadata.organization", metadata.extra.get("organization")),
            ("dct:conformsTo", metadata.conforms_to_uris),
            ("netcdf.variables", metadata.columns),
            ("DCATDataset.temporal", metadata.date_fields),
            ("DCATDataset.spatial", metadata.spatial_fields),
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
                    "netcdf_readable_metadata_scan",
                )
