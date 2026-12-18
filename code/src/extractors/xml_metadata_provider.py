from pathlib import Path
import xml.etree.ElementTree as ET

from src.data_models.extracted_metadata_model import ExtractedMetadata
from src.extractors.file_metadata_provider import FileMetadataProvider


class XMLMetadataProvider(FileMetadataProvider):
    """
    Extracts root, namespaces and explicit xml:lang metadata from XML files.
    """

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix.lower() == ".xml"

    def extract(self, file_path: Path) -> ExtractedMetadata:
        metadata = self._base_metadata(file_path)
        namespace_events = ET.iterparse(file_path, events=("start", "start-ns"))
        root_seen = False
        namespaces = set()
        languages = set()
        element_count = 0
        for event, value in namespace_events:
            if event == "start-ns":
                namespaces.add(value[1])
                continue
            element = value
            element_count += 1
            if not root_seen:
                metadata.root_element = self._strip_namespace(element.tag)
                root_seen = True
            lang = element.attrib.get("{http://www.w3.org/XML/1998/namespace}lang")
            if lang:
                uri = self.vocabulary_matcher.language_uri(lang)
                if uri:
                    languages.add(uri)
            if element_count >= 10000:
                break

        metadata.namespaces = sorted(namespaces)
        metadata.detected_languages = sorted(languages)
        metadata.record_count = element_count
        self._add_xml_evidence(metadata)
        return metadata

    @staticmethod
    def _strip_namespace(tag: str) -> str:
        return tag.rsplit("}", 1)[-1] if "}" in tag else tag

    @staticmethod
    def _add_xml_evidence(metadata: ExtractedMetadata) -> None:
        for field_name, value in [
            ("xml.root_element", metadata.root_element),
            ("xml.namespaces", metadata.namespaces),
            ("DCATDataset.language", metadata.detected_languages),
        ]:
            if value:
                metadata.add_evidence(
                    field_name,
                    value,
                    str(metadata.file_path),
                    0.95,
                    "xml_structure_scan",
                )
