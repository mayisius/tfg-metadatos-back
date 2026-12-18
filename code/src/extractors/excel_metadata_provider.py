from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider
from src.utilities.constants import DATE_FIELD_HINTS, LANGUAGE_FIELD_HINTS


class ExcelMetadataProvider(FileMetadataProvider):
    """
    Extracts workbook structure from XLSX/XLSM without third-party dependencies.
    """

    _EXTENSIONS = {".xlsx", ".xlsm"}
    _MAIN_NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    _REL_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() in self._EXTENSIONS

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        with zipfile.ZipFile(file_path) as archive:
            metadata.sheet_names = self._sheet_names(archive)
            shared_strings = self._shared_strings(archive)
            first_sheet = self._first_sheet_name(archive)
            if first_sheet:
                metadata.columns = self._first_row_values(archive, first_sheet, shared_strings)
                metadata.column_count = len(metadata.columns)
                metadata.date_fields = [
                    column
                    for column in metadata.columns
                    if any(hint in column.lower() for hint in DATE_FIELD_HINTS)
                ]
            metadata.detected_languages = self._workbook_languages(archive)
        self._add_excel_evidence(metadata)
        return metadata

    def _sheet_names(self, archive: zipfile.ZipFile) -> list[str]:
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        return [
            sheet.attrib.get("name", "")
            for sheet in workbook.findall(f".//{self._MAIN_NS}sheet")
            if sheet.attrib.get("name")
        ]

    def _shared_strings(self, archive: zipfile.ZipFile) -> list[str]:
        if "xl/sharedStrings.xml" not in archive.namelist():
            return []
        root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
        strings = []
        for item in root.findall(f".//{self._MAIN_NS}si"):
            strings.append("".join(text.text or "" for text in item.findall(f".//{self._MAIN_NS}t")))
        return strings

    def _workbook_languages(self, archive: zipfile.ZipFile) -> list[str]:
        if "docProps/core.xml" not in archive.namelist():
            return []
        root = ET.fromstring(archive.read("docProps/core.xml"))
        languages = set()
        for element in root.iter():
            if element.tag.endswith("language") and element.text:
                uri = self.vocabulary_matcher.language_uri(element.text)
                if uri:
                    languages.add(uri)
        return sorted(languages)

    @staticmethod
    def _first_sheet_name(archive: zipfile.ZipFile) -> str | None:
        for name in archive.namelist():
            if name.startswith("xl/worksheets/sheet") and name.endswith(".xml"):
                return name
        return None

    def _first_row_values(
        self,
        archive: zipfile.ZipFile,
        sheet_name: str,
        shared_strings: list[str],
    ) -> list[str]:
        root = ET.fromstring(archive.read(sheet_name))
        first_row = root.find(f".//{self._MAIN_NS}row")
        if first_row is None:
            return []
        values = []
        for cell in first_row.findall(f"{self._MAIN_NS}c"):
            value_node = cell.find(f"{self._MAIN_NS}v")
            if value_node is None or value_node.text is None:
                values.append("")
                continue
            if cell.attrib.get("t") == "s":
                values.append(shared_strings[int(value_node.text)])
            else:
                values.append(value_node.text)
        return [value.strip() for value in values if value.strip()]

    @staticmethod
    def _add_excel_evidence(metadata: ExtractedMetadata) -> None:
        for field_name, value in [
            ("spreadsheet.sheets", metadata.sheet_names),
            ("spreadsheet.columns", metadata.columns),
            ("DCATDataset.temporal", metadata.date_fields),
        ]:
            if value:
                metadata.add_evidence(
                    field_name,
                    value,
                    str(metadata.file_path),
                    0.85,
                    "xlsx_openxml_structure_scan",
                )
