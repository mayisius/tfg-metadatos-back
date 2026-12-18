from dataclasses import dataclass
from pathlib import Path
import mimetypes


@dataclass(frozen=True)
class FileTypeInfo:
    extension: str
    mime_type: str | None
    dataset_kind: str


class FileTypeDetector:
    """
    Detects file families from extension and MIME type.
    """

    _KIND_BY_EXTENSION = {
        ".csv": "tabular",
        ".tsv": "tabular",
        ".txt": "text",
        ".json": "json",
        ".jsonl": "json_lines",
        ".ndjson": "json_lines",
        ".geojson": "geojson",
        ".xml": "xml",
        ".wfs": "wfs",
        ".xlsx": "spreadsheet",
        ".xlsm": "spreadsheet",
        ".xls": "spreadsheet",
        ".ods": "spreadsheet",
        ".parquet": "columnar",
        ".nc": "netcdf",
        ".netcdf": "netcdf",
        ".zip": "archive",
        ".gz": "compressed",
        ".gzip": "compressed",
        ".bz2": "compressed",
        ".xz": "compressed",
        ".7z": "archive",
        ".rar": "archive",
    }

    def detect(self, file_path: str | Path) -> FileTypeInfo:
        path = Path(file_path)
        extension = path.suffix.lower()
        mime_type = mimetypes.guess_type(path.name)[0]
        dataset_kind = self._KIND_BY_EXTENSION.get(extension, "binary")
        return FileTypeInfo(
            extension=extension,
            mime_type=mime_type,
            dataset_kind=dataset_kind,
        )
