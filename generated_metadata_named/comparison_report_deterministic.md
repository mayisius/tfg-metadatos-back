# Metadata Comparison Report

- Manual dir: `/Users/pilarjara/EDACCIT_metadata/datasets/metadata`
- Generated dir: `generated_metadata_named`
- Scope: `deterministic`
- Compared files: `11`
- Average coverage: `69.81%`
- Average equality: `71.69%`

## FC-lastcycle-daily-Castellón.jsonld

- Generated: `FC-lastcycle-daily-Castellón.jsonld`
- Coverage: `27/40 (67.50%)`
- Equal covered values: `18/27 (66.67%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `13`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:accrualPeriodicity.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@type`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@language`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@value`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- ... `5` more

### Different values

Count: `9`

- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://www.puertos.es/`
  - generated: `https://www.puertos.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `fc-lastcycle-daily-castellon`
  - generated: `FC-lastcycle-daily-Castellón.nc`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:36.912640+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:36.912640+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://opendap.puertos.es/thredds/catalog/circulation_coastal_cas/latest-files/catalog.html?dataset=circulation_coastal_cas/latest-files...`
  - generated: `https://example.org/datasets/fc-lastcycle-daily-castellon`
- `@graph.dcat:Distribution[0].dcat:mediaType.@id`
  - manual: `https://www.iana.org/assignments/media-types/application/netcdf`
  - generated: `https://www.iana.org/assignments/media-types/application/x-netcdf`
- ... `1` more

### Extra generated paths

Count: `19`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- `@graph.dcat:Distribution[0].dcat:downloadURL[0].@id`
- `@graph.dcat:Distribution[0].dct:conformsTo[0].@id`
- `@graph.dcat:Distribution[0].dct:issued.@type`
- ... `11` more

### Ignored by scope

- Manual fields ignored: `73`
- Generated fields ignored: `35`

## FC-lastcycle-daily-Ibiza.jsonld

- Generated: `FC-lastcycle-daily-Ibiza.jsonld`
- Coverage: `27/40 (67.50%)`
- Equal covered values: `18/27 (66.67%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `13`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:accrualPeriodicity.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@type`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@language`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@value`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- ... `5` more

### Different values

Count: `9`

- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://www.puertos.es/`
  - generated: `https://www.puertos.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `fc-lastcycle-daily-ibiza`
  - generated: `FC-lastcycle-daily-Ibiza.nc`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:37.425010+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:37.425010+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://opendap.puertos.es/thredds/catalog/circulation_coastal_ibi/latest-files/catalog.html?dataset=circulation_coastal_ibi/latest-files...`
  - generated: `https://example.org/datasets/fc-lastcycle-daily-ibiza`
- `@graph.dcat:Distribution[0].dcat:mediaType.@id`
  - manual: `https://www.iana.org/assignments/media-types/application/netcdf`
  - generated: `https://www.iana.org/assignments/media-types/application/x-netcdf`
- ... `1` more

### Extra generated paths

Count: `19`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- `@graph.dcat:Distribution[0].dcat:downloadURL[0].@id`
- `@graph.dcat:Distribution[0].dct:conformsTo[0].@id`
- `@graph.dcat:Distribution[0].dct:issued.@type`
- ... `11` more

### Ignored by scope

- Manual fields ignored: `67`
- Generated fields ignored: `35`

## FC-lastcycle-daily-Maó-Mahón.jsonld

- Generated: `FC-lastcycle-daily-Maó-Mahón.jsonld`
- Coverage: `27/40 (67.50%)`
- Equal covered values: `18/27 (66.67%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `13`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:accrualPeriodicity.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@type`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@language`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@value`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- ... `5` more

### Different values

Count: `9`

- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://www.puertos.es/`
  - generated: `https://www.puertos.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `fc-lastcycle-daily-mahon`
  - generated: `FC-lastcycle-daily-Maó:Mahón.nc`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:36.722222+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:36.722222+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://opendap.puertos.es/thredds/catalog/circulation_coastal_mao/latest-files/catalog.html?dataset=circulation_coastal_mao/latest-files...`
  - generated: `https://example.org/datasets/fc-lastcycle-daily-mahon`
- `@graph.dcat:Distribution[0].dcat:mediaType.@id`
  - manual: `https://www.iana.org/assignments/media-types/application/netcdf`
  - generated: `https://www.iana.org/assignments/media-types/application/x-netcdf`
- ... `1` more

### Extra generated paths

Count: `19`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- `@graph.dcat:Distribution[0].dcat:downloadURL[0].@id`
- `@graph.dcat:Distribution[0].dct:conformsTo[0].@id`
- `@graph.dcat:Distribution[0].dct:issued.@type`
- ... `11` more

### Ignored by scope

- Manual fields ignored: `75`
- Generated fields ignored: `35`

## FC-lastcycle-daily-Palma.jsonld

- Generated: `FC-lastcycle-daily-Palma.jsonld`
- Coverage: `27/40 (67.50%)`
- Equal covered values: `18/27 (66.67%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `13`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:accrualPeriodicity.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@type`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@language`
- `@graph.dcat:Dataset[0].dct:spatial.rdfs:label.@value`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- ... `5` more

### Different values

Count: `9`

- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://www.puertos.es/`
  - generated: `https://www.puertos.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `fc-lastcycle-daily-palma`
  - generated: `FC-lastcycle-daily-Palma.nc`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:36.890103+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2026-04-12`
  - generated: `2026-05-31T08:08:36.890103+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://opendap.puertos.es/thredds/catalog/circulation_coastal_pam/latest-files/catalog.html?dataset=circulation_coastal_pam/latest-files...`
  - generated: `https://example.org/datasets/fc-lastcycle-daily-palma`
- `@graph.dcat:Distribution[0].dcat:mediaType.@id`
  - manual: `https://www.iana.org/assignments/media-types/application/netcdf`
  - generated: `https://www.iana.org/assignments/media-types/application/x-netcdf`
- ... `1` more

### Extra generated paths

Count: `19`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- `@graph.dcat:Distribution[0].dcat:downloadURL[0].@id`
- `@graph.dcat:Distribution[0].dct:conformsTo[0].@id`
- `@graph.dcat:Distribution[0].dct:issued.@type`
- ... `11` more

### Ignored by scope

- Manual fields ignored: `73`
- Generated fields ignored: `35`

## adif-railwaylink-wfs.jsonld

- Generated: `adif-railwaylink-wfs.jsonld`
- Coverage: `25/38 (65.79%)`
- Equal covered values: `20/25 (80.00%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:DataService': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'dct:Location': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `13`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:accrualPeriodicity.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@id`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@value`
- ... `5` more

### Different values

Count: `5`

- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://ideadif.adif.es/`
  - generated: `https://www.adif.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `adif-tramificacion-comun-railwaylink`
  - generated: `adif-railwaylink-wfs.wfs`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2025-09-26T12:19:45`
  - generated: `2026-02-12T11:32:11Z`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://ideadif.adif.es/services/wfs`
  - generated: `https://example.org/datasets/adif-railwaylink-wfs`
- `@graph.foaf:Agent[0].foaf:homepage.@id`
  - manual: `https://www.adif.es/`
  - generated: `https://www.adif.es`

### Extra generated paths

Count: `28`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[1].@id`
- `@graph.dcat:Dataset[0].dct:issued.@type`
- `@graph.dcat:Dataset[0].dct:issued.@value`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[1].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- ... `20` more

### Ignored by scope

- Manual fields ignored: `106`
- Generated fields ignored: `36`

## aecfa-slots-nap.jsonld

- Generated: `aecfa-slots-nap.jsonld`
- Coverage: `28/48 (58.33%)`
- Equal covered values: `16/28 (57.14%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 2, 'foaf:Agent': 2}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `20`

- `@graph.dcat:Dataset[0].dcat:distribution[1].@id`
- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:accrualPeriodicity.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@id`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@type`
- ... `12` more

### Different values

Count: `12`

- `@graph.dcat:Catalog[0].dct:publisher.@id`
  - manual: `urn:org:ministerio-transportes`
  - generated: `urn:org:aecfa`
- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://nap.transportes.gob.es`
  - generated: `https://nap.mitma.es`
- `@graph.dcat:Dataset[0].dcat:distribution[0].@id`
  - manual: `urn:distribution:aecfa-slots-gtfs`
  - generated: `urn:dataset:aecfa-slots#distribution`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `aecfa-slots`
  - generated: `aecfa-slots-nap.txt`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2026-02-12`
  - generated: `2026-05-31T08:08:35.154531+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2026-05-13`
  - generated: `2026-05-31T08:08:35.154531+00:00`
- ... `4` more

### Extra generated paths

Count: `21`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:temporal[0].@type`
- `@graph.dcat:Dataset[0].dct:temporal[0].dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal[0].dcat:endDate.@value`
- `@graph.dcat:Dataset[0].dct:temporal[0].dcat:startDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal[0].dcat:startDate.@value`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- ... `13` more

### Ignored by scope

- Manual fields ignored: `59`
- Generated fields ignored: `31`

## aemet-historical-daily-climatology-station.jsonld

- Generated: `aemet-historical-daily-climatology-station.jsonld`
- Coverage: `26/34 (76.47%)`
- Equal covered values: `22/26 (84.62%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:DataService': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `8`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@id`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@value`
- `@graph.dcat:Distribution[0].dcat:accessService.@id`

### Different values

Count: `4`

- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://www.aemet.es/es/datos_abiertos`
  - generated: `https://www.aemet.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `aemet-valores-climatologicos-diarios-estacion`
  - generated: `aemet-historical-daily-climatology-station.json`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://opendata.aemet.es/opendata/api/valores/climatologicos/diarios/datos/fechaini/2024-11-06T00:00:00UTC/fechafin/2024-11-08T23:59:59U...`
  - generated: `https://example.org/datasets/aemet-historical-daily-climatology-station`
- `@graph.foaf:Agent[0].foaf:homepage.@id`
  - manual: `https://www.aemet.es/es/portada`
  - generated: `https://www.aemet.es`

### Extra generated paths

Count: `24`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:issued.@type`
- `@graph.dcat:Dataset[0].dct:issued.@value`
- `@graph.dcat:Dataset[0].dct:modified.@type`
- `@graph.dcat:Dataset[0].dct:modified.@value`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:temporal[0].@type`
- `@graph.dcat:Dataset[0].dct:temporal[0].dcat:endDate.@type`
- ... `16` more

### Ignored by scope

- Manual fields ignored: `101`
- Generated fields ignored: `32`

## aemet-weather-daily-municipal-es.jsonld

- Generated: `aemet-weather-daily-municipal-es.jsonld`
- Coverage: `28/38 (73.68%)`
- Equal covered values: `21/28 (75.00%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:DataService': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 2, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `10`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@id`
- `@graph.dcat:Distribution[0].dcat:accessService.@id`
- `@graph.foaf:Agent[0].foaf:name[0].@language`
- `@graph.foaf:Agent[0].foaf:name[0].@value`
- `@graph.foaf:Agent[1].@id`
- `@graph.foaf:Agent[1].@type`
- `@graph.foaf:Agent[1].foaf:homepage.@id`
- ... `2` more

### Different values

Count: `7`

- `@graph.dcat:Catalog[0].dct:publisher.@id`
  - manual: `urn:org:esri-spain`
  - generated: `urn:org:aemet`
- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://www.esri.es/es-es/home`
  - generated: `https://www.aemet.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `aemet-weather-daily-municipal-es`
  - generated: `aemet-weather-daily-municipal-es.json`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2025-12-01T15:56:15Z`
  - generated: `2026-05-31T08:08:35.198992+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2025-12-02T14:17:55Z`
  - generated: `2026-05-31T08:08:35.198992+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://services1.arcgis.com/nCKYwcSONQTkPA4K/arcgis/rest/services/Predicción_Meteorológica_diaria_de_España_(Fuente_Aemet)/FeatureServer`
  - generated: `https://example.org/datasets/aemet-weather-daily-municipal-es`
- `@graph.foaf:Agent[0].foaf:homepage.@id`
  - manual: `https://www.aemet.es/es/portada`
  - generated: `https://www.aemet.es`

### Extra generated paths

Count: `17`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- `@graph.dcat:Distribution[0].dcat:downloadURL[0].@id`
- `@graph.dcat:Distribution[0].dct:issued.@type`
- `@graph.dcat:Distribution[0].dct:issued.@value`
- `@graph.dcat:Distribution[0].dct:language[0].@id`
- ... `9` more

### Ignored by scope

- Manual fields ignored: `101`
- Generated fields ignored: `34`

## copernicus.era5.single-levels.wind-wave.hourly.jsonld

- Generated: `copernicus.era5.single-levels.wind-wave.hourly.jsonld`
- Coverage: `30/41 (73.17%)`
- Equal covered values: `22/30 (73.33%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:DataService': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 2, 'vcard:Kind': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 2, 'spdx:Checksum': 1}`

### Missing paths

Count: `11`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@value`
- `@graph.dcat:Distribution[0].dcat:accessService.@id`
- `@graph.foaf:Agent[0].foaf:name[0].@language`
- ... `3` more

### Different values

Count: `8`

- `@graph.dcat:Catalog[0].dct:language[0].@id`
  - manual: `http://publications.europa.eu/resource/authority/language/ENG`
  - generated: `http://publications.europa.eu/resource/authority/language/SPA`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `10.24381/cds.adbb2d47`
  - generated: `copernicus.era5.single-levels.wind-wave.hourly.v1.nc`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2018-06-14`
  - generated: `2026-05-31T11:14:48.189827+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2026-05-31`
  - generated: `2026-05-31T11:14:48.186991+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=download`
  - generated: `https://example.org/datasets/copernicus-era5-single-levels-wind-wave-hourly`
- `@graph.dcat:Distribution[0].dcat:mediaType.@id`
  - manual: `https://www.iana.org/assignments/media-types/application/netcdf`
  - generated: `https://www.iana.org/assignments/media-types/application/x-netcdf`

### Extra generated paths

Count: `20`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[0].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- `@graph.dcat:Distribution[0].dcat:downloadURL[0].@id`
- `@graph.dcat:Distribution[0].dct:conformsTo[0].@id`
- `@graph.dcat:Distribution[0].dct:issued.@type`
- `@graph.dcat:Distribution[0].dct:issued.@value`
- ... `12` more

### Ignored by scope

- Manual fields ignored: `96`
- Generated fields ignored: `42`

## espana-aeropuertos-trafico-civil.jsonld

- Generated: `espana-aeropuertos-trafico-civil.jsonld`
- Coverage: `27/34 (79.41%)`
- Equal covered values: `23/27 (85.19%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'dct:Location': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `7`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@id`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@value`

### Different values

Count: `4`

- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `espana-aeropuertos-trafico-civil-2016`
  - generated: `espana-aeropuertos-trafico-civil-2016.zip`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:gYear`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2016`
  - generated: `2026-05-31T08:08:35.201195+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://centrodedescargas.cnig.es/CentroDescargas/busquedaRedirigida.do?ruta=PUBLICACION_CNIG_DATOS_VARIOS/aneTematico/Espana_Aeropuertos...`
  - generated: `https://example.org/datasets/espana-aeropuertos-trafico-civil-2016`

### Extra generated paths

Count: `26`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:conformsTo[0].@id`
- `@graph.dcat:Dataset[0].dct:modified.@type`
- `@graph.dcat:Dataset[0].dct:modified.@value`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[1].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- ... `18` more

### Ignored by scope

- Manual fields ignored: `44`
- Generated fields ignored: `40`

## ign-railway-stations-feature-api.jsonld

- Generated: `ign-railway-stations-feature-api.jsonld`
- Coverage: `27/38 (71.05%)`
- Equal covered values: `18/27 (66.67%)`
- Manual node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1}`
- Generated node types: `{'dcat:Catalog': 1, 'dcat:CatalogRecord': 1, 'dcat:Dataset': 1, 'dcat:Distribution': 1, 'foaf:Agent': 1, 'spdx:Checksum': 1}`

### Missing paths

Count: `11`

- `@graph.dcat:Dataset[0].dcat:landingPage.@id`
- `@graph.dcat:Dataset[0].dct:spatial.@id`
- `@graph.dcat:Dataset[0].dct:temporal.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:endDate.@value`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@type`
- `@graph.dcat:Dataset[0].dct:temporal.dcat:startDate.@value`
- `@graph.foaf:Agent[0].foaf:name[0].@language`
- ... `3` more

### Different values

Count: `9`

- `@graph.dcat:Catalog[0].dct:publisher.@id`
  - manual: `urn:org:ign`
  - generated: `urn:org:ign-cnig`
- `@graph.dcat:Catalog[0].foaf:homepage.@id`
  - manual: `https://www.ign.es/`
  - generated: `https://www.ign.es`
- `@graph.dcat:Dataset[0].dct:identifier`
  - manual: `ign-red-ferrocarriles-estaciones`
  - generated: `ign-railway-stations-feature-api.json`
- `@graph.dcat:Dataset[0].dct:issued.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:issued.@value`
  - manual: `2024-06-14`
  - generated: `2026-05-31T08:08:35.202302+00:00`
- `@graph.dcat:Dataset[0].dct:modified.@type`
  - manual: `xsd:date`
  - generated: `xsd:dateTime`
- `@graph.dcat:Dataset[0].dct:modified.@value`
  - manual: `2025-07-17`
  - generated: `2026-05-31T08:08:35.202302+00:00`
- `@graph.dcat:Distribution[0].dcat:accessURL.@id`
  - manual: `https://www.arcgis.com/home/item.html?id=c68d7c5e350c47cb9ad7ac491c327115`
  - generated: `https://example.org/datasets/ign-railway-stations-feature-api`
- ... `1` more

### Extra generated paths

Count: `17`

- `@graph.dcat:Dataset[0].dcat:landingPage[0].@id`
- `@graph.dcat:Dataset[0].dct:spatial[0].@id`
- `@graph.dcat:Dataset[0].dct:type[0].@id`
- `@graph.dcat:Distribution[0].dcat:byteSize`
- `@graph.dcat:Distribution[0].dcat:downloadURL[0].@id`
- `@graph.dcat:Distribution[0].dct:issued.@type`
- `@graph.dcat:Distribution[0].dct:issued.@value`
- `@graph.dcat:Distribution[0].dct:language[0].@id`
- ... `9` more

### Ignored by scope

- Manual fields ignored: `56`
- Generated fields ignored: `40`

