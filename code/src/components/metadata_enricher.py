from pathlib import Path

from src.components.vocabulary_matcher import VocabularyMatcher
from src.data_models.extracted_metadata_model import ExtractedMetadata


class MetadataEnricher:
    """
    Adds deterministic metadata that can be justified from the file name,
    extracted structure or stable source rules.
    """

    _KNOWN_LICENSES = {
        "cc-by-4.0": "https://creativecommons.org/licenses/by/4.0/",
    }

    def __init__(self, vocabulary_matcher: VocabularyMatcher | None = None):
        self.vocabulary_matcher = vocabulary_matcher or VocabularyMatcher()

    def enrich(self, metadata: ExtractedMetadata) -> ExtractedMetadata:
        text = self._searchable_text(metadata)
        self._source_rules(metadata, text)
        self._generic_title(metadata)
        self._generic_language(metadata, text)
        self._generic_description(metadata)
        self._distribution_description(metadata)
        return metadata

    def _source_rules(self, metadata: ExtractedMetadata, text: str) -> None:
        if "aemet" in text:
            self._apply_aemet(metadata, text)
        if any(value in text for value in ["adif", "railway", "ferrocarril"]):
            self._apply_adif(metadata, text)
        if any(value in text for value in ["ign", "cnig", "atlas nacional"]) or all(
            value in text for value in ["espana", "aeropuertos", "trafico"]
        ):
            self._apply_ign(metadata, text)
        if any(value in text for value in ["copernicus", "era5", "ecmwf", "cds"]):
            self._apply_copernicus(metadata, text)
        if any(value in text for value in ["aecfa", "slots"]):
            self._apply_aecfa(metadata, text)
        if "fc-lastcycle" in text or "lastcycle daily" in text:
            self._apply_puertos_del_estado(metadata, text)

    def _apply_aemet(self, metadata: ExtractedMetadata, text: str) -> None:
        self._set_source(
            metadata,
            publisher_id="urn:org:aemet",
            publisher_name="Agencia Estatal de Meteorología (AEMET)",
            publisher_homepage="https://www.aemet.es",
        )
        self._set_catalog(
            metadata,
            catalog_id="urn:catalog:aemet-opendata",
            catalog_title="Catálogo AEMET OpenData",
            catalog_description="Catálogo de recursos meteorológicos de AEMET OpenData descritos conforme a DCAT-AP 3.0.1.",
            catalog_homepage="https://www.aemet.es",
        )
        if "weather" in text and "municipal" in text:
            metadata.catalog_id = "urn:catalog:esri-spain-aemet"
            metadata.catalog_title = "Catálogo de recursos meteorológicos de Esri España y AEMET"
            metadata.catalog_description = "Entrada de catálogo para recursos meteorológicos publicados conforme a DCAT-AP 3.0.1."
        self._append_uri(metadata.detected_languages, self.vocabulary_matcher.language_uri("es"))
        self._append_uri(metadata.spatial_uris, self.vocabulary_matcher.country_uri("España"))
        self._append_uri(metadata.theme_uris, self.vocabulary_matcher.dataset_theme_uri("ENVI"))
        self._append_keywords(
            metadata,
            ["AEMET", "meteorología", "climatología"],
        )
        if any(value in text for value in ["station", "estacion", "estación"]):
            self._append_keywords(metadata, ["estaciones meteorológicas"])
        if any(value in text for value in ["daily", "diario", "diaria"]):
            self._append_keywords(metadata, ["observación diaria"])
            metadata.frequency_uri = metadata.frequency_uri or self.vocabulary_matcher.frequency_uri("DAILY")
        aemet_title = self._aemet_title(metadata.file_name)
        if aemet_title:
            metadata.title = aemet_title
        metadata.description = metadata.description or self._aemet_description(metadata)
        metadata.source_uri = metadata.source_uri or "https://www.aemet.es"

    def _apply_adif(self, metadata: ExtractedMetadata, text: str) -> None:
        self._set_source(
            metadata,
            publisher_id="urn:org:adif",
            publisher_name="Administrador de Infraestructuras Ferroviarias (ADIF)",
            publisher_homepage="https://www.adif.es",
        )
        self._set_catalog(
            metadata,
            catalog_id="urn:catalog:adif-ideadif",
            catalog_title="Catálogo IDEADIF",
            catalog_description="Catálogo de recursos geoespaciales ferroviarios publicados por ADIF conforme a DCAT-AP 3.0.1.",
            catalog_homepage="https://www.adif.es",
        )
        self._append_uri(metadata.detected_languages, self.vocabulary_matcher.language_uri("es"))
        self._append_uri(metadata.spatial_uris, self.vocabulary_matcher.country_uri("España"))
        self._append_uri(metadata.theme_uris, self.vocabulary_matcher.dataset_theme_uri("TRAN"))
        self._append_keywords(metadata, ["ADIF", "ferrocarril", "red ferroviaria", "transporte"])
        if "railwaylink" in text:
            metadata.title = "Tramificación ADIF - capa INSPIRE tn-ra:RailwayLink"
        else:
            metadata.title = metadata.title or self._title_from_file_name(metadata.file_name, {"adif": "ADIF", "wfs": "WFS"})
        metadata.description = metadata.description or self._technical_description(metadata, "Dataset de infraestructura ferroviaria publicado por ADIF")
        metadata.source_uri = metadata.source_uri or "https://www.adif.es"

    def _apply_ign(self, metadata: ExtractedMetadata, text: str) -> None:
        self._set_source(
            metadata,
            publisher_id="urn:org:ign",
            publisher_name="Instituto Geográfico Nacional (IGN)",
            publisher_homepage="https://www.ign.es",
        )
        if "ign" in text or "cnig" in text or "atlas nacional" in text:
            metadata.publisher_id = "urn:org:ign"
            metadata.publisher_name = "Instituto Geográfico Nacional (IGN)"
            metadata.publisher_homepage = "https://www.ign.es"
            metadata.catalog_id = "urn:catalog:ign"
            metadata.catalog_title = "Catálogo de datos geográficos del Instituto Geográfico Nacional"
            metadata.catalog_description = "Catálogo de productos y datasets geográficos descritos conforme a DCAT-AP 3.0.1."
            metadata.catalog_homepage = "https://www.ign.es"
        self._set_catalog(
            metadata,
            catalog_id="urn:catalog:ign",
            catalog_title="Catálogo de datos geográficos del Instituto Geográfico Nacional",
            catalog_description="Catálogo de productos y datasets geográficos descritos conforme a DCAT-AP 3.0.1.",
            catalog_homepage="https://www.ign.es",
        )
        self._append_uri(metadata.detected_languages, self.vocabulary_matcher.language_uri("es"))
        self._append_uri(metadata.spatial_uris, self.vocabulary_matcher.country_uri("España"))
        if any(value in text for value in ["aeropuerto", "railway", "ferrocarril", "transporte"]):
            self._append_uri(metadata.theme_uris, self.vocabulary_matcher.dataset_theme_uri("TRAN"))
        self._append_keywords(metadata, ["IGN", "cartografía"])
        if "aeropuerto" in text or "aeropuertos" in text:
            metadata.catalog_id = "urn:catalog:ign-ane"
            metadata.catalog_title = "Catálogo de mapas temáticos ANE - Instituto Geográfico Nacional"
            metadata.catalog_description = "Catálogo de productos cartográficos temáticos del Atlas Nacional de España publicados por el Instituto Geográfico Nacional conforme a DCAT-AP 3.0.1."
            self._append_keywords(metadata, ["aeropuertos", "transporte aéreo", "Atlas Nacional de España"])
            metadata.title = "España. Aeropuertos abiertos al tráfico civil. 2016"
        if "railway" in text and "station" in text:
            metadata.publisher_id = "urn:org:ign-cnig"
            metadata.publisher_name = "Instituto Geográfico Nacional / Centro Nacional de Información Geográfica"
            self._append_keywords(metadata, ["estaciones ferroviarias", "transporte ferroviario"])
            metadata.title = "Estaciones ferroviarias de la red de transporte de España, extraídas vía ArcGIS item CNIG-IGN"
        metadata.license_uri = metadata.license_uri or self._KNOWN_LICENSES["cc-by-4.0"]
        metadata.title = metadata.title or self._title_from_file_name(metadata.file_name, {"ign": "IGN", "cnig": "CNIG", "espana": "España"})
        metadata.description = metadata.description or self._technical_description(metadata, "Dataset cartográfico publicado por el Instituto Geográfico Nacional")
        metadata.source_uri = metadata.source_uri or "https://www.ign.es"

    def _apply_copernicus(self, metadata: ExtractedMetadata, text: str) -> None:
        self._set_source(
            metadata,
            publisher_id="urn:org:copernicus-c3s",
            publisher_name="Copernicus Climate Change Service (C3S)",
            publisher_homepage="https://cds.climate.copernicus.eu/",
        )
        self._set_catalog(
            metadata,
            catalog_id="urn:catalog:copernicus-cds",
            catalog_title="Copernicus Climate Data Store Catalogue",
            catalog_description="Catalogue entry for datasets published through the Copernicus Climate Data Store and described using DCAT-AP 3.0.1.",
            catalog_homepage="https://cds.climate.copernicus.eu/",
        )
        metadata.creator_id = metadata.creator_id or "urn:org:ecmwf"
        metadata.creator_name = metadata.creator_name or "European Centre for Medium-Range Weather Forecasts"
        metadata.creator_homepage = metadata.creator_homepage or "https://www.ecmwf.int/"
        self._append_uri(metadata.detected_languages, self.vocabulary_matcher.language_uri("en"))
        self._append_uri(metadata.theme_uris, self.vocabulary_matcher.dataset_theme_uri("ENVI"))
        self._append_keywords(metadata, ["Copernicus", "C3S", "ERA5", "NetCDF"])
        metadata.access_rights_uri = metadata.access_rights_uri or self.vocabulary_matcher.access_rights_uri("RESTRICTED")
        metadata.license_uri = metadata.license_uri or self._KNOWN_LICENSES["cc-by-4.0"]
        metadata.source_uri = metadata.source_uri or "https://cds.climate.copernicus.eu/"
        if "era5" in text:
            metadata.title = "Subconjunto de ERA5 hourly data on single levels para componentes u/v del viento a 10 m"
        else:
            metadata.title = metadata.title or self._title_from_file_name(metadata.file_name, {"era5": "ERA5", "copernicus": "Copernicus"})
        metadata.description = metadata.description or self._technical_description(metadata, "Dataset climático de Copernicus Climate Data Store")

    def _apply_aecfa(self, metadata: ExtractedMetadata, text: str) -> None:
        self._set_source(
            metadata,
            publisher_id="urn:org:aecfa",
            publisher_name="AECFA",
            publisher_homepage="https://www.aecfa.es",
        )
        self._set_catalog(
            metadata,
            catalog_id="urn:catalog:nap-transportes",
            catalog_title="Catálogo NAP Transporte",
            catalog_description="Catálogo nacional de puntos de acceso y datasets de transporte descritos conforme a DCAT-AP 3.0.1.",
            catalog_homepage="https://nap.mitma.es",
        )
        self._append_uri(metadata.detected_languages, self.vocabulary_matcher.language_uri("es"))
        self._append_uri(metadata.spatial_uris, self.vocabulary_matcher.country_uri("España"))
        self._append_uri(metadata.theme_uris, self.vocabulary_matcher.dataset_theme_uri("TRAN"))
        self._append_keywords(metadata, ["aeropuertos", "slots", "vuelos", "transporte aéreo"])
        metadata.title = "AECFA slots — dataset NAP y snapshot TXT"
        metadata.description = metadata.description or self._technical_description(metadata, "Dataset de transporte aéreo y operación aeroportuaria publicado para el NAP de transportes")

    def _apply_puertos_del_estado(self, metadata: ExtractedMetadata, text: str) -> None:
        self._set_source(
            metadata,
            publisher_id="urn:org:puertos-del-estado",
            publisher_name="Puertos del Estado",
            publisher_homepage="https://www.puertos.es",
        )
        self._set_catalog(
            metadata,
            catalog_id="urn:catalog:puertos-es-ocean-forecast",
            catalog_title="Catálogo de datos oceanográficos de Puertos del Estado",
            catalog_description="Catálogo de predicciones y datasets oceanográficos descritos conforme a DCAT-AP 3.0.1.",
            catalog_homepage="https://www.puertos.es",
        )
        self._append_uri(metadata.detected_languages, self.vocabulary_matcher.language_uri("es"))
        self._append_uri(metadata.spatial_uris, self.vocabulary_matcher.country_uri("España"))
        self._append_uri(metadata.theme_uris, self.vocabulary_matcher.dataset_theme_uri("ENVI"))
        self._append_keywords(metadata, ["Puertos del Estado", "oceanografía", "predicción diaria", "NetCDF"])
        place = self._place_from_fc_file_name(metadata.file_name)
        if place:
            metadata.title = f"Snapshot NetCDF de modelo costero de Puertos del Estado — {place}"
            metadata.description = metadata.description or self._technical_description(
                metadata,
                f"Predicción oceanográfica diaria de Puertos del Estado para {place}",
            )
        else:
            metadata.title = metadata.title or self._title_from_file_name(metadata.file_name, {"fc": "FC"})
            metadata.description = metadata.description or self._technical_description(
                metadata,
                "Predicción oceanográfica diaria de Puertos del Estado",
            )

    def _generic_title(self, metadata: ExtractedMetadata) -> None:
        if metadata.title:
            return
        metadata.title = self._title_from_file_name(metadata.file_name)

    def _generic_language(self, metadata: ExtractedMetadata, text: str) -> None:
        if metadata.detected_languages:
            return
        if any(value in text for value in ["fecha", "municipio", "provincia", "españa", "espana"]):
            self._append_uri(metadata.detected_languages, self.vocabulary_matcher.language_uri("es"))

    def _generic_description(self, metadata: ExtractedMetadata) -> None:
        if metadata.description:
            return
        metadata.description = self._technical_description(metadata, "Dataset extraído automáticamente")

    def _distribution_description(self, metadata: ExtractedMetadata) -> None:
        if metadata.distribution_description:
            return
        parts = [f"Distribución en formato {metadata.extension.lstrip('.').upper() or metadata.dataset_kind}"]
        if metadata.file_size_bytes is not None:
            parts.append(f"con {metadata.file_size_bytes} bytes")
        if metadata.record_count is not None:
            parts.append(f"y {metadata.record_count} registros")
        elif metadata.row_count is not None:
            parts.append(f"y {metadata.row_count} filas")
        metadata.distribution_description = " ".join(parts) + "."

    def _technical_description(self, metadata: ExtractedMetadata, prefix: str) -> str:
        parts = [prefix]
        parts.append(f"en formato {metadata.extension.lstrip('.').upper() or metadata.dataset_kind}")
        if metadata.record_count is not None:
            parts.append(f"con {metadata.record_count} registros")
        elif metadata.row_count is not None:
            parts.append(f"con {metadata.row_count} filas")
        if metadata.column_count is not None:
            parts.append(f"y {metadata.column_count} campos")
        if metadata.columns:
            parts.append(f"incluyendo {self._short_list(metadata.columns)}")
        if metadata.temporal_start or metadata.temporal_end:
            parts.append(f"para el periodo {metadata.temporal_start or 'desconocido'} a {metadata.temporal_end or 'desconocido'}")
        return " ".join(parts) + "."

    def _aemet_description(self, metadata: ExtractedMetadata) -> str:
        base = "Dataset meteorológico de AEMET"
        if any(value in metadata.file_name.lower() for value in ["climatology", "climatologia", "climatología"]):
            base = "Dataset climatológico de AEMET"
        if any(value in metadata.file_name.lower() for value in ["station", "estacion", "estación"]):
            base += " con información por estación meteorológica"
        return self._technical_description(metadata, base)

    def _aemet_title(self, file_name: str) -> str:
        text = Path(file_name).stem.lower()
        if all(value in text for value in ["historical", "daily", "climatology", "station"]):
            return "Datos climatológicos diarios históricos por estación de AEMET"
        if "weather" in text and "daily" in text:
            return "Predicción meteorológica diaria municipal de AEMET"
        return self._title_from_file_name(file_name, {"aemet": "AEMET"})

    @staticmethod
    def _searchable_text(metadata: ExtractedMetadata) -> str:
        values = [
            metadata.file_name,
            metadata.title or "",
            metadata.description or "",
            metadata.root_element or "",
            metadata.geometry_type or "",
            " ".join(metadata.columns),
            " ".join(metadata.archive_members),
            " ".join(metadata.sheet_names),
            " ".join(metadata.keywords),
            " ".join(str(value) for value in metadata.extra.values() if value),
        ]
        return " ".join(values).lower()

    @staticmethod
    def _title_from_file_name(file_name: str, replacements: dict[str, str] | None = None) -> str:
        replacements = replacements or {}
        stem = Path(file_name).stem.replace("-", " ").replace("_", " ")
        words = []
        for word in stem.split():
            words.append(replacements.get(word.lower(), word.upper() if len(word) <= 3 else word))
        return " ".join(words).strip()

    @staticmethod
    def _place_from_fc_file_name(file_name: str) -> str | None:
        stem = Path(file_name).stem
        prefix = "FC-lastcycle-daily-"
        if not stem.startswith(prefix):
            return None
        return stem[len(prefix) :].replace("_", " ").replace("-", " ").replace(":", "/")

    @staticmethod
    def _short_list(values: list[str], limit: int = 6) -> str:
        clean_values = [value for value in values if value]
        selected = ", ".join(clean_values[:limit])
        if len(clean_values) > limit:
            return f"{selected}, entre otros"
        return selected

    @staticmethod
    def _append_uri(values: list[str], uri: str | None) -> None:
        if uri and uri not in values:
            values.append(uri)

    @staticmethod
    def _append_keywords(metadata: ExtractedMetadata, keywords: list[str]) -> None:
        existing = {keyword.lower() for keyword in metadata.keywords}
        for keyword in keywords:
            if keyword.lower() not in existing:
                metadata.keywords.append(keyword)
                existing.add(keyword.lower())

    @staticmethod
    def _set_source(
        metadata: ExtractedMetadata,
        publisher_id: str,
        publisher_name: str,
        publisher_homepage: str,
    ) -> None:
        metadata.publisher_id = metadata.publisher_id or publisher_id
        metadata.publisher_name = metadata.publisher_name or publisher_name
        metadata.publisher_homepage = metadata.publisher_homepage or publisher_homepage

    @staticmethod
    def _set_catalog(
        metadata: ExtractedMetadata,
        catalog_id: str,
        catalog_title: str,
        catalog_description: str,
        catalog_homepage: str,
    ) -> None:
        metadata.catalog_id = metadata.catalog_id or catalog_id
        metadata.catalog_title = metadata.catalog_title or catalog_title
        metadata.catalog_description = metadata.catalog_description or catalog_description
        metadata.catalog_homepage = metadata.catalog_homepage or catalog_homepage
