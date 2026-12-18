from pathlib import Path
import struct
import zipfile

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider


class ShapefileZipMetadataProvider(FileMetadataProvider):
    """
    Extracts reliable metadata from ZIP archives containing ESRI Shapefile parts.
    """

    _REQUIRED_EXTENSIONS = {".shp", ".shx", ".dbf"}
    _SHAPE_TYPES = {
        0: "Null Shape",
        1: "Point",
        3: "PolyLine",
        5: "Polygon",
        8: "MultiPoint",
        11: "PointZ",
        13: "PolyLineZ",
        15: "PolygonZ",
        18: "MultiPointZ",
        21: "PointM",
        23: "PolyLineM",
        25: "PolygonM",
        28: "MultiPointM",
        31: "MultiPatch",
    }

    def can_handle(self, file_path: Path) -> bool:
        if file_path.suffix.lower() != ".zip":
            return False
        try:
            with zipfile.ZipFile(file_path) as archive:
                extensions = {Path(name).suffix.lower() for name in archive.namelist()}
            return self._REQUIRED_EXTENSIONS.issubset(extensions)
        except zipfile.BadZipFile:
            return False

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        with zipfile.ZipFile(file_path) as archive:
            members = [member.filename for member in archive.infolist() if not member.is_dir()]
            metadata.archive_members = members
            metadata.dataset_kind = "shapefile_archive"
            metadata.dataset_type_uri = self.vocabulary_matcher.dataset_type_uri(
                metadata.dataset_kind
            )
            metadata.extra["internal_format"] = "ESRI Shapefile"

            shp_name = self._first_member_with_extension(members, ".shp")
            dbf_name = self._first_member_with_extension(members, ".dbf")
            prj_name = self._first_member_with_extension(members, ".prj")
            cpg_name = self._first_member_with_extension(members, ".cpg")

            if shp_name:
                self._extract_shp_header(metadata, archive.read(shp_name))
            if dbf_name:
                self._extract_dbf_header(metadata, archive.read(dbf_name))
            if prj_name:
                metadata.coordinate_reference_system = archive.read(prj_name).decode(
                    "utf-8",
                    errors="replace",
                ).strip()
                epsg = self._epsg_from_prj(metadata.coordinate_reference_system)
                if epsg:
                    metadata.conforms_to_uris.append(
                        f"http://www.opengis.net/def/crs/EPSG/0/{epsg}"
                    )
            if cpg_name:
                metadata.encoding = archive.read(cpg_name).decode("ascii", errors="replace").strip()

        self._add_geospatial_signals(metadata)
        self._add_shapefile_evidence(metadata)
        return metadata

    @staticmethod
    def _epsg_from_prj(value: str | None) -> str | None:
        if not value:
            return None
        if "ETRS_1989" in value or "4258" in value:
            return "4258"
        if "WGS_1984" in value or "4326" in value:
            return "4326"
        return None

    @staticmethod
    def _first_member_with_extension(members: list[str], extension: str) -> str | None:
        for member in members:
            if Path(member).suffix.lower() == extension:
                return member
        return None

    def _extract_shp_header(self, metadata: ExtractedMetadata, content: bytes) -> None:
        if len(content) < 100:
            return
        shape_type = struct.unpack("<i", content[32:36])[0]
        metadata.geometry_type = self._SHAPE_TYPES.get(shape_type, f"ShapeType {shape_type}")
        xmin, ymin, xmax, ymax = struct.unpack("<4d", content[36:68])
        metadata.bbox = (xmin, ymin, xmax, ymax)
        metadata.spatial_fields = ["geometry"]

    @staticmethod
    def _extract_dbf_header(metadata: ExtractedMetadata, content: bytes) -> None:
        if len(content) < 33:
            return
        metadata.record_count = struct.unpack("<I", content[4:8])[0]
        header_length = struct.unpack("<H", content[8:10])[0]
        fields = []
        offset = 32
        while offset + 32 <= min(header_length, len(content)):
            if content[offset] == 0x0D:
                break
            raw_name = content[offset : offset + 11].split(b"\x00", 1)[0]
            name = raw_name.decode("ascii", errors="replace").strip()
            if name:
                fields.append(name)
            offset += 32
        metadata.columns = fields
        metadata.column_count = len(fields)

    def _add_geospatial_signals(self, metadata: ExtractedMetadata) -> None:
        searchable_text = " ".join([metadata.file_name, *metadata.archive_members]).lower()
        if any(value in searchable_text for value in ["espana", "españa"]):
            country = self.vocabulary_matcher.country_uri("España")
            if country:
                metadata.spatial_uris = [country]

        if any(value in searchable_text for value in ["aeropuerto", "aeropuertos", "railway", "tren"]):
            theme = self.vocabulary_matcher.dataset_theme_uri("TRAN")
            if theme:
                metadata.theme_uris = [theme]

        keywords = ["Shapefile", "geoespacial"]
        if "aeropuerto" in searchable_text or "aeropuertos" in searchable_text:
            keywords.extend(["aeropuertos", "tráfico civil"])
        metadata.keywords = keywords
        metadata.title = self._title_from_file_name(metadata.file_name)

    @staticmethod
    def _title_from_file_name(file_name: str) -> str:
        stem = Path(file_name).stem.replace("-", " ").replace("_", " ")
        replacements = {"espana": "España"}
        words = [replacements.get(word.lower(), word) for word in stem.split()]
        return " ".join(words).strip()

    @staticmethod
    def _add_shapefile_evidence(metadata: ExtractedMetadata) -> None:
        evidence_values = [
            ("archive.members", metadata.archive_members),
            ("metadata.internal_format", metadata.extra.get("internal_format")),
            ("shapefile.record_count", metadata.record_count),
            ("shapefile.fields", metadata.columns),
            ("shapefile.geometry_type", metadata.geometry_type),
            ("shapefile.bbox", metadata.bbox),
            ("shapefile.crs", metadata.coordinate_reference_system),
            ("shapefile.encoding", metadata.encoding),
            ("dct:conformsTo", metadata.conforms_to_uris),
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
                    0.95,
                    "zip_shapefile_header_scan",
                )
