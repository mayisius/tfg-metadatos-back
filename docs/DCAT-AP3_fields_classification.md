# DCAT-AP 3.0 Fields Classification for LLM Automation

## Complete Classification Table

| Nº  | Class                | Class IRI               | Property Type | Property               | Property IRI                   | LLM (Dataset Only) | LLM (Dataset + Link) | Value Type |
| --- | -------------------- | ----------------------- | ------------- | ---------------------- | ------------------------------ | ------------------ | -------------------- | ---------- |
| 1   | Activity             | prov:Activity           |               |                        |                                | false              | false                | n/a        |
| 2   | Agent                | foaf:Agent              | Mandatory     | name                   | foaf:name                      | true               | true                 | free       |
| 3   | Agent                | foaf:Agent              | Recommended   | type                   | dct:type                       | true               | true                 | set        |
| 4   | Attribution          | prov:Attribution        |               |                        |                                | false              | false                | n/a        |
| 5   | Catalogue            | dcat:Catalog            | Mandatory     | description            | dct:description                | true               | true                 | free       |
| 6   | Catalogue            | dcat:Catalog            | Mandatory     | publisher              | dct:publisher                  | false              | true                 | free       |
| 7   | Catalogue            | dcat:Catalog            | Mandatory     | title                  | dct:title                      | true               | true                 | free       |
| 8   | Catalogue            | dcat:Catalog            | Recommended   | dataset                | dcat:dataset                   | false              | false                | free       |
| 9   | Catalogue            | dcat:Catalog            | Recommended   | geographical coverage  | dct:spatial                    | true               | true                 | free       |
| 10  | Catalogue            | dcat:Catalog            | Recommended   | homepage               | foaf:homepage                  | false              | true                 | free       |
| 11  | Catalogue            | dcat:Catalog            | Recommended   | language               | dct:language                   | true               | true                 | set        |
| 12  | Catalogue            | dcat:Catalog            | Recommended   | licence                | dct:license                    | false              | true                 | set        |
| 13  | Catalogue            | dcat:Catalog            | Recommended   | modification date      | dct:modified                   | false              | true                 | free       |
| 14  | Catalogue            | dcat:Catalog            | Recommended   | release date           | dct:issued                     | false              | true                 | free       |
| 15  | Catalogue            | dcat:Catalog            | Recommended   | service                | dcat:service                   | false              | false                | free       |
| 16  | Catalogue            | dcat:Catalog            | Recommended   | themes                 | dcat:themeTaxonomy             | false              | true                 | set        |
| 17  | Catalogue            | dcat:Catalog            | Optional      | applicable legislation | dcatap:applicableLegislation   | false              | false                | set        |
| 18  | Catalogue            | dcat:Catalog            | Optional      | catalogue              | dcat:catalog                   | false              | false                | free       |
| 19  | Catalogue            | dcat:Catalog            | Optional      | creator                | dct:creator                    | false              | true                 | free       |
| 20  | Catalogue            | dcat:Catalog            | Optional      | has part               | dct:hasPart                    | false              | false                | free       |
| 21  | Catalogue            | dcat:Catalog            | Optional      | record                 | dcat:record                    | false              | false                | free       |
| 22  | Catalogue            | dcat:Catalog            | Optional      | rights                 | dct:rights                     | false              | false                | set        |
| 23  | Catalogue            | dcat:Catalog            | Optional      | temporal coverage      | dct:temporal                   | true               | true                 | free       |
| 24  | Catalogue Record     | dcat:CatalogRecord      | Mandatory     | modification date      | dct:modified                   | false              | true                 | free       |
| 25  | Catalogue Record     | dcat:CatalogRecord      | Mandatory     | primary topic          | foaf:primaryTopic              | false              | false                | free       |
| 26  | Catalogue Record     | dcat:CatalogRecord      | Recommended   | application profile    | dct:conformsTo                 | false              | false                | set        |
| 27  | Catalogue Record     | dcat:CatalogRecord      | Recommended   | change type            | adms:status                    | false              | false                | set        |
| 28  | Catalogue Record     | dcat:CatalogRecord      | Recommended   | listing date           | dct:issued                     | false              | true                 | free       |
| 29  | Catalogue Record     | dcat:CatalogRecord      | Optional      | description            | dct:description                | true               | true                 | free       |
| 30  | Catalogue Record     | dcat:CatalogRecord      | Optional      | language               | dct:language                   | true               | true                 | set        |
| 31  | Catalogue Record     | dcat:CatalogRecord      | Optional      | source metadata        | dct:source                     | false              | true                 | free       |
| 32  | Catalogue Record     | dcat:CatalogRecord      | Optional      | title                  | dct:title                      | true               | true                 | free       |
| 33  | Catalogued Resource  | dcat:Resource           |               |                        |                                | false              | false                | n/a        |
| 34  | Checksum             | spdx:Checksum           | Mandatory     | algorithm              | spdx:algorithm                 | false              | false                | set        |
| 35  | Checksum             | spdx:Checksum           | Mandatory     | checksum value         | spdx:checksumValue             | false              | false                | free       |
| 36  | Checksum Algorithm   | spdx:ChecksumAlgorithm  |               |                        |                                | false              | false                | n/a        |
| 37  | Concept              | skos:Concept            | Mandatory     | preferred label        | skos:prefLabel                 | true               | true                 | free       |
| 38  | Concept Scheme       | skos:ConceptScheme      | Mandatory     | title                  | dct:title                      | true               | true                 | free       |
| 39  | Data Service         | dcat:DataService        | Mandatory     | endpoint URL           | dcat:endpointURL               | false              | true                 | free       |
| 40  | Data Service         | dcat:DataService        | Mandatory     | title                  | dct:title                      | true               | true                 | free       |
| 41  | Data Service         | dcat:DataService        | Recommended   | conforms to            | dct:conformsTo                 | false              | true                 | set        |
| 42  | Data Service         | dcat:DataService        | Recommended   | contact point          | dcat:contactPoint              | false              | true                 | free       |
| 43  | Data Service         | dcat:DataService        | Recommended   | endpoint description   | dcat:endpointDescription       | true               | true                 | free       |
| 44  | Data Service         | dcat:DataService        | Recommended   | keyword                | dcat:keyword                   | true               | true                 | free       |
| 45  | Data Service         | dcat:DataService        | Recommended   | publisher              | dct:publisher                  | false              | true                 | free       |
| 46  | Data Service         | dcat:DataService        | Recommended   | serves dataset         | dcat:servesDataset             | false              | false                | free       |
| 47  | Data Service         | dcat:DataService        | Recommended   | theme                  | dcat:theme                     | true               | true                 | set        |
| 48  | Data Service         | dcat:DataService        | Optional      | access rights          | dct:accessRights               | false              | false                | set        |
| 49  | Data Service         | dcat:DataService        | Optional      | applicable legislation | dcatap:applicableLegislation   | false              | false                | set        |
| 50  | Data Service         | dcat:DataService        | Optional      | description            | dct:description                | true               | true                 | free       |
| 51  | Data Service         | dcat:DataService        | Optional      | documentation          | foaf:page                      | false              | true                 | free       |
| 52  | Data Service         | dcat:DataService        | Optional      | format                 | dct:format                     | false              | true                 | set        |
| 53  | Data Service         | dcat:DataService        | Optional      | landing page           | dcat:landingPage               | false              | true                 | free       |
| 54  | Data Service         | dcat:DataService        | Optional      | licence                | dct:license                    | false              | true                 | set        |
| 55  | Dataset              | dcat:Dataset            | Mandatory     | description            | dct:description                | true               | true                 | free       |
| 56  | Dataset              | dcat:Dataset            | Mandatory     | title                  | dct:title                      | true               | true                 | free       |
| 57  | Dataset              | dcat:Dataset            | Recommended   | contact point          | dcat:contactPoint              | false              | true                 | free       |
| 58  | Dataset              | dcat:Dataset            | Recommended   | dataset distribution   | dcat:distribution              | false              | false                | free       |
| 59  | Dataset              | dcat:Dataset            | Recommended   | geographical coverage  | dct:spatial                    | true               | true                 | free       |
| 60  | Dataset              | dcat:Dataset            | Recommended   | keyword                | dcat:keyword                   | true               | true                 | free       |
| 61  | Dataset              | dcat:Dataset            | Recommended   | publisher              | dct:publisher                  | false              | true                 | free       |
| 62  | Dataset              | dcat:Dataset            | Recommended   | temporal coverage      | dct:temporal                   | true               | true                 | free       |
| 63  | Dataset              | dcat:Dataset            | Recommended   | theme                  | dcat:theme                     | true               | true                 | set        |
| 64  | Dataset              | dcat:Dataset            | Optional      | access rights          | dct:accessRights               | false              | false                | set        |
| 65  | Dataset              | dcat:Dataset            | Optional      | applicable legislation | dcatap:applicableLegislation   | false              | false                | set        |
| 66  | Dataset              | dcat:Dataset            | Optional      | conforms to            | dct:conformsTo                 | false              | true                 | set        |
| 67  | Dataset              | dcat:Dataset            | Optional      | creator                | dct:creator                    | false              | true                 | free       |
| 68  | Dataset              | dcat:Dataset            | Optional      | documentation          | foaf:page                      | false              | true                 | free       |
| 69  | Dataset              | dcat:Dataset            | Optional      | frequency              | dct:accrualPeriodicity         | false              | true                 | set        |
| 70  | Dataset              | dcat:Dataset            | Optional      | has version            | dcat:hasVersion                | false              | false                | free       |
| 71  | Dataset              | dcat:Dataset            | Optional      | identifier             | dct:identifier                 | false              | false                | free       |
| 72  | Dataset              | dcat:Dataset            | Optional      | in series              | dcat:inSeries                  | false              | false                | free       |
| 73  | Dataset              | dcat:Dataset            | Optional      | is referenced by       | dct:isReferencedBy             | false              | false                | free       |
| 74  | Dataset              | dcat:Dataset            | Optional      | landing page           | dcat:landingPage               | false              | true                 | free       |
| 75  | Dataset              | dcat:Dataset            | Optional      | language               | dct:language                   | true               | true                 | set        |
| 76  | Dataset              | dcat:Dataset            | Optional      | modification date      | dct:modified                   | false              | true                 | free       |
| 77  | Dataset              | dcat:Dataset            | Optional      | other identifier       | adms:identifier                | false              | false                | free       |
| 78  | Dataset              | dcat:Dataset            | Optional      | provenance             | dct:provenance                 | false              | true                 | free       |
| 79  | Dataset              | dcat:Dataset            | Optional      | qualified attribution  | prov:qualifiedAttribution      | false              | false                | free       |
| 80  | Dataset              | dcat:Dataset            | Optional      | qualified relation     | dcat:qualifiedRelation         | false              | false                | free       |
| 81  | Dataset              | dcat:Dataset            | Optional      | related resource       | dct:relation                   | false              | false                | free       |
| 82  | Dataset              | dcat:Dataset            | Optional      | release date           | dct:issued                     | false              | true                 | free       |
| 83  | Dataset              | dcat:Dataset            | Optional      | sample                 | adms:sample                    | false              | true                 | free       |
| 84  | Dataset              | dcat:Dataset            | Optional      | source                 | dct:source                     | false              | true                 | free       |
| 85  | Dataset              | dcat:Dataset            | Optional      | spatial resolution     | dcat:spatialResolutionInMeters | false              | false                | free       |
| 86  | Dataset              | dcat:Dataset            | Optional      | temporal resolution    | dcat:temporalResolution        | false              | false                | free       |
| 87  | Dataset              | dcat:Dataset            | Optional      | type                   | dct:type                       | true               | true                 | set        |
| 88  | Dataset              | dcat:Dataset            | Optional      | version                | dcat:version                   | false              | true                 | free       |
| 89  | Dataset              | dcat:Dataset            | Optional      | version notes          | adms:versionNotes              | true               | true                 | free       |
| 90  | Dataset              | dcat:Dataset            | Optional      | was generated by       | prov:wasGeneratedBy            | false              | false                | free       |
| 91  | Dataset Series       | dcat:DatasetSeries      | Mandatory     | description            | dct:description                | true               | true                 | free       |
| 92  | Dataset Series       | dcat:DatasetSeries      | Mandatory     | title                  | dct:title                      | true               | true                 | free       |
| 93  | Dataset Series       | dcat:DatasetSeries      | Recommended   | contact point          | dcat:contactPoint              | false              | true                 | free       |
| 94  | Dataset Series       | dcat:DatasetSeries      | Recommended   | geographical coverage  | dct:spatial                    | true               | true                 | free       |
| 95  | Dataset Series       | dcat:DatasetSeries      | Recommended   | publisher              | dct:publisher                  | false              | true                 | free       |
| 96  | Dataset Series       | dcat:DatasetSeries      | Optional      | applicable legislation | dcatap:applicableLegislation   | false              | false                | set        |
| 97  | Dataset Series       | dcat:DatasetSeries      | Optional      | frequency              | dct:accrualPeriodicity         | false              | true                 | set        |
| 98  | Dataset Series       | dcat:DatasetSeries      | Optional      | modification date      | dct:modified                   | false              | true                 | free       |
| 99  | Dataset Series       | dcat:DatasetSeries      | Optional      | release date           | dct:issued                     | false              | true                 | free       |
| 100 | Dataset Series       | dcat:DatasetSeries      | Optional      | temporal coverage      | dct:temporal                   | true               | true                 | free       |
| 101 | Distribution         | dcat:Distribution       | Mandatory     | access URL             | dcat:accessURL                 | false              | true                 | free       |
| 102 | Distribution         | dcat:Distribution       | Recommended   | availability           | dcatap:availability            | false              | true                 | set        |
| 103 | Distribution         | dcat:Distribution       | Recommended   | description            | dct:description                | true               | true                 | free       |
| 104 | Distribution         | dcat:Distribution       | Recommended   | format                 | dct:format                     | false              | true                 | set        |
| 105 | Distribution         | dcat:Distribution       | Recommended   | licence                | dct:license                    | false              | true                 | set        |
| 106 | Distribution         | dcat:Distribution       | Optional      | access service         | dcat:accessService             | false              | true                 | free       |
| 107 | Distribution         | dcat:Distribution       | Optional      | applicable legislation | dcatap:applicableLegislation   | false              | false                | set        |
| 108 | Distribution         | dcat:Distribution       | Optional      | byte size              | dcat:byteSize                  | false              | false                | free       |
| 109 | Distribution         | dcat:Distribution       | Optional      | checksum               | spdx:checksum                  | false              | false                | free       |
| 110 | Distribution         | dcat:Distribution       | Optional      | compression format     | dcat:compressFormat            | false              | false                | set        |
| 111 | Distribution         | dcat:Distribution       | Optional      | documentation          | foaf:page                      | false              | true                 | free       |
| 112 | Distribution         | dcat:Distribution       | Optional      | download URL           | dcat:downloadURL               | false              | true                 | free       |
| 113 | Distribution         | dcat:Distribution       | Optional      | has policy             | odrl:hasPolicy                 | false              | false                | free       |
| 114 | Distribution         | dcat:Distribution       | Optional      | language               | dct:language                   | true               | true                 | set        |
| 115 | Distribution         | dcat:Distribution       | Optional      | linked schemas         | dct:conformsTo                 | false              | true                 | set        |
| 116 | Distribution         | dcat:Distribution       | Optional      | media type             | dcat:mediaType                 | false              | true                 | set        |
| 117 | Distribution         | dcat:Distribution       | Optional      | modification date      | dct:modified                   | false              | true                 | free       |
| 118 | Distribution         | dcat:Distribution       | Optional      | packaging format       | dcat:packageFormat             | false              | false                | set        |
| 119 | Distribution         | dcat:Distribution       | Optional      | release date           | dct:issued                     | false              | true                 | free       |
| 120 | Distribution         | dcat:Distribution       | Optional      | rights                 | dct:rights                     | false              | false                | set        |
| 121 | Distribution         | dcat:Distribution       | Optional      | spatial resolution     | dcat:spatialResolutionInMeters | false              | false                | free       |
| 122 | Distribution         | dcat:Distribution       | Optional      | status                 | adms:status                    | false              | false                | set        |
| 123 | Distribution         | dcat:Distribution       | Optional      | temporal resolution    | dcat:temporalResolution        | false              | false                | free       |
| 124 | Distribution         | dcat:Distribution       | Optional      | title                  | dct:title                      | true               | true                 | free       |
| 125 | Document             | foaf:Document           |               |                        |                                | false              | false                | n/a        |
| 126 | Frequency            | dct:Frequency           |               |                        |                                | false              | false                | n/a        |
| 127 | Geometry             | locn:Geometry           |               |                        |                                | false              | false                | n/a        |
| 128 | Identifier           | adms:Identifier         | Mandatory     | notation               | skos:notation                  | false              | false                | free       |
| 129 | Kind                 | vcard:Kind              |               |                        |                                | false              | false                | n/a        |
| 130 | Legal Resource       | eli:LegalResource       |               |                        |                                | false              | false                | n/a        |
| 131 | Licence Document     | dct:LicenseDocument     | Recommended   | type                   | dct:type                       | false              | true                 | set        |
| 132 | Linguistic system    | dct:LinguisticSystem    |               |                        |                                | false              | false                | n/a        |
| 133 | Literal              | rdfs:Literal            |               |                        |                                | false              | false                | n/a        |
| 134 | Location             | dct:Location            | Recommended   | bbox                   | dcat:bbox                      | false              | false                | free       |
| 135 | Location             | dct:Location            | Recommended   | centroid               | dcat:centroid                  | false              | false                | free       |
| 136 | Location             | dct:Location            | Optional      | geometry               | locn:geometry                  | false              | false                | free       |
| 137 | Media Type           | dct:MediaType           |               |                        |                                | false              | false                | n/a        |
| 138 | Media Type or Extent | dct:MediaTypeOrExtent   |               |                        |                                | false              | false                | n/a        |
| 139 | Period of Time       | dct:PeriodOfTime        | Recommended   | end date               | dcat:endDate                   | false              | true                 | free       |
| 140 | Period of Time       | dct:PeriodOfTime        | Recommended   | start date             | dcat:startDate                 | false              | true                 | free       |
| 141 | Period of Time       | dct:PeriodOfTime        | Optional      | beginning              | time:hasBeginning              | false              | false                | free       |
| 142 | Period of Time       | dct:PeriodOfTime        | Optional      | end                    | time:hasEnd                    | false              | false                | free       |
| 143 | Policy               | odrl:Policy             |               |                        |                                | false              | false                | n/a        |
| 144 | Provenance Statement | dct:ProvenanceStatement |               |                        |                                | false              | false                | n/a        |
| 145 | Relationship         | dcat:Relationship       | Mandatory     | had role               | dcat:hadRole                   | false              | false                | set        |
| 146 | Relationship         | dcat:Relationship       | Mandatory     | relation               | dct:relation                   | false              | false                | free       |
| 147 | Resource             | rdfs:Resource           |               |                        |                                | false              | false                | n/a        |
| 148 | Rights statement     | dct:RightsStatement     |               |                        |                                | false              | false                | n/a        |
| 149 | Role                 | dcat:Role               |               |                        |                                | false              | false                | n/a        |
| 150 | Standard             | dct:Standard            |               |                        |                                | false              | false                | n/a        |

## LLM Automation Percentage by Scenario

- Total rows: 150  
- Rows without property (pure classes): 17  
- Evaluatable properties: 133  

## Scenario 1: Structured Dataset Only

### Classification

- Automatable: 28  
- Not automatable: 105  

### Percentage (based on 133 properties)

- Automatable: 28/133 ≈ 21%
- Not automatable: 105/133 ≈ 79 %
- Automatable (Mandatory): 10/20 = 50%
- Automatable (Recommended): 12/39 ≈ 30,77%

## Scenario 2: Dataset + Descriptive Link

### Classification

- Automatable: 62  
- Not automatable: 71  

### Percentage (based on 133 properties)

- Automatable: 62/133 ≈ 47%
- Not automatable: 71/133 ≈ 53%
- Automatable (Mandatory): 14/20 = 70%
- Automatable (Recommended): 33/39 ≈ 84,62%

## Minimum metadata for a dataset to be considered as DCAT-AP compliant

| Nº  | Class        | Class IRI         | Property Type | Property             | Property IRI      | LLM (Dataset Only) | LLM (Dataset + Link) | Value Type | Sovity Mandatory |
| --- | ------------ | ----------------- | ------------- | -------------------- | ----------------- | ------------------ | -------------------- | ---------- | ---------------- |
| 1   | Catalogue    | dcat:Catalog      | Mandatory     | title                | dct:title         | true               | true                 | free       | false            |
| 2   | Catalogue    | dcat:Catalog      | Mandatory     | description          | dct:description   | true               | true                 | free       | false            |
| 3   | Catalogue    | dcat:Catalog      | Mandatory     | publisher            | dct:publisher     | false              | true                 | free       | false            |
| 4   | Catalogue    | dcat:Catalog      | Recommended   | dataset              | dcat:dataset      | false              | false                | free       | false            |
| 5   | Agent        | foaf:Agent        | Mandatory     | name                 | foaf:name         | true               | true                 | free       | false            |
| 6   | Agent        | foaf:Agent        | Optional      | homepage             | foaf:homepage     | false              | true                 | free       | false            |
| 7   | Dataset      | dcat:Dataset      | Optional      | identifier           | dct:identifier    | false              | false                | free       | true             |
| 8   | Dataset      | dcat:Dataset      | Mandatory     | title                | dct:title         | true               | true                 | free       | true             |
| 9   | Dataset      | dcat:Dataset      | Mandatory     | description          | dct:description   | true               | true                 | free       | true             |
| 10  | Dataset      | dcat:Dataset      | Optional      | language             | dct:language      | true               | true                 | set        | false            |
| 11  | Dataset      | dcat:Dataset      | Optional      | licence              | dct:license       | false              | false                | set        | true             |
| 12  | Dataset      | dcat:Dataset      | Optional      | landing page         | dcat:landingPage  | false              | false                | free       | false            |
| 13  | Dataset      | dcat:Dataset      | Recommended   | keyword              | dcat:keyword      | true               | true                 | free       | false            |
| 14  | Dataset      | dcat:Dataset      | Recommended   | publisher            | dct:publisher     | false              | true                 | free       | true             |
| 15  | Dataset      | dcat:Dataset      | Recommended   | dataset distribution | dcat:distribution | false              | false                | free       | true             |
| 16  | Distribution | dcat:Distribution | Recommended   | format               | dct:format        | false              | true                 | set        | true             |
| 17  | Distribution | dcat:Distribution | Optional      | media type           | dcat:mediaType    | false              | true                 | set        | false            |
| 18  | Distribution | dcat:Distribution | Mandatory     | access URL           | dcat:accessURL    | false              | false                | free       | true             |
| 19  | Distribution | dcat:Distribution | Recommended   | description          | dct:description   | true               | true                 | free       | false            |
