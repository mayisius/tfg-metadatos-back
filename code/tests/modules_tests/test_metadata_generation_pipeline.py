from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest

from src.modules.metadata_generation_pipeline import MetadataGenerationPipeline


class MetadataGenerationPipelineTest(unittest.TestCase):
    def test_csv_metadata_is_mapped_to_dcat(self):
        with TemporaryDirectory() as directory:
            dataset_path = Path(directory) / "sample.csv"
            dataset_path.write_text(
                "id,fecha,lat,lon,idioma\n1,2026-01-01,40.4,-3.7,es\n",
                encoding="utf-8",
            )

            manager, metadata = MetadataGenerationPipeline().build_manager(dataset_path)
            jsonld = manager.generate_jsonld()

        self.assertEqual(metadata.extension, ".csv")
        self.assertEqual(metadata.dataset_kind, "tabular")
        self.assertEqual(metadata.date_fields, ["fecha"])
        self.assertEqual(metadata.spatial_fields, ["lat", "lon"])
        self.assertEqual(
            metadata.detected_languages,
            ["http://publications.europa.eu/resource/authority/language/SPA"],
        )
        self.assertIn("@graph", jsonld)

    def test_aemet_json_is_enriched_deterministically(self):
        with TemporaryDirectory() as directory:
            dataset_path = Path(directory) / "aemet-historical-daily-climatology-station.json"
            dataset_path.write_text(
                json.dumps(
                    {
                        "data": [
                            {
                                "fecha": "2026-01-01",
                                "indicativo": "3195",
                                "tmed": "12.4",
                                "prec": "0.0",
                            },
                            {
                                "fecha": "2026-01-03",
                                "indicativo": "3195",
                                "tmed": "11.8",
                                "prec": "1.2",
                            },
                        ]
                    }
                ),
                encoding="utf-8",
            )

            manager, metadata = MetadataGenerationPipeline().build_manager(
                dataset_path,
                dataset_url="https://example.org/datasets/aemet-historical-daily-climatology-station",
                record_id="urn:record:aemet-historical-daily-climatology-station",
            )
            jsonld = manager.generate_jsonld()
            by_type = {node["@type"]: node for node in jsonld["@graph"]}

        self.assertEqual(metadata.publisher_id, "urn:org:aemet")
        self.assertEqual(metadata.temporal_start, "2026-01-01T00:00:00")
        self.assertEqual(metadata.temporal_end, "2026-01-03T00:00:00")
        self.assertIn("http://publications.europa.eu/resource/authority/data-theme/ENVI", metadata.theme_uris)
        self.assertIn("http://publications.europa.eu/resource/authority/country/ESP", metadata.spatial_uris)
        self.assertIn("AEMET", metadata.keywords)
        self.assertEqual(
            metadata.title,
            "Datos climatológicos diarios históricos por estación de AEMET",
        )
        self.assertEqual(by_type["dcat:Catalog"]["@id"], "urn:catalog:aemet-opendata")
        self.assertEqual(by_type["foaf:Agent"]["@id"], "urn:org:aemet")
        self.assertIn("dct:title", by_type["dcat:Dataset"])
        self.assertEqual(
            by_type["dcat:Dataset"]["dct:title"]["@value"],
            "Datos climatológicos diarios históricos por estación de AEMET",
        )
        self.assertIn("dct:description", by_type["dcat:Dataset"])
        self.assertEqual(
            by_type["dcat:Dataset"]["dct:publisher"]["@id"],
            "urn:org:aemet",
        )
        self.assertEqual(
            by_type["dcat:Dataset"]["dcat:theme"][0]["@id"],
            "http://publications.europa.eu/resource/authority/data-theme/ENVI",
        )
        self.assertEqual(
            by_type["dcat:Dataset"]["dct:spatial"][0]["@id"],
            "http://publications.europa.eu/resource/authority/country/ESP",
        )


if __name__ == "__main__":
    unittest.main()
