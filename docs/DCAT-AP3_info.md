# DCAT-AP 3.0 Metadata Modeling Framework for Dataset Catalogues

[![Standard: DCAT-AP 3.0.1](https://img.shields.io/badge/Standard-DCAT--AP%203.0.1-blue.svg?style=flat-square)](https://joinup.ec.europa.eu/collection/semantic-interoperability-community-semic/solution/dcat-application-profile-data-portals-europe)
[![Format: RDF Model](https://img.shields.io/badge/Model-RDF-purple.svg?style=flat-square)](https://www.w3.org/RDF/)
[![Validation: SHACL](https://img.shields.io/badge/Validation-SHACL-green.svg?style=flat-square)](https://www.w3.org/TR/shacl/)
[![Status: Production](https://img.shields.io/badge/Status-Production-brightgreen.svg?style=flat-square)](#)

## Table of Contents
* [1. Abstract](#1-abstract)
* [2. Conceptual Overview](#2-conceptual-overview)
* [3. Core Entities](#3-core-entities)
* [4. Property Model and Cardinalities](#4-property-model-and-cardinalities)
* [5. Value Representation Constraints](#5-value-representation-constraints)
* [6. Auxiliary Classes](#6-auxiliary-classes)
* [7. Complementary Vocabularies](#7-complementary-vocabularies)
* [8. RDF and Validation Model](#8-rdf-and-validation-model)
* [9. Architectural Outcome](#9-architectural-outcome)

## 1. Abstract
This specification describes the **DCAT-AP 3.0.1 metadata model**, an application profile of the W3C DCAT vocabulary designed to ensure interoperability of data catalogues across Europe.

DCAT-AP is an **RDF semantic profile**, not a format. It defines:

- Classes (types of resources)  
- Properties associated with each class  
- Cardinalities (Mandatory, Recommended, Optional)  
- Formal constraints expressed using SHACL  

Each element of the model represents:

> A class or a property, including its level of obligation and expected value structure.

## 2. Conceptual Overview

The model is organized around five main blocks:

1. Catalogue  
2. Dataset  
3. Distribution  
4. Data services  
5. Auxiliary entities  

These components represent the lifecycle of data publication, from cataloguing to access.

## 3. Core Entities

### Catalogue (`dcat:Catalog`)

A catalogue represents a collection of datasets and/or services.

**Mandatory properties**
- `dct:title`
- `dct:description`
- `dct:publisher`

These ensure minimal identification and institutional accountability.

**Recommended properties**
- `dcat:dataset`
- `dcat:service`
- `dct:spatial`
- `dct:language`
- `dct:issued`
- `dct:modified`

They allow the description of scope, coverage, and maintenance.

**Optional properties**
- `dcat:catalog`
- `dct:creator`
- `dct:temporal`
- `dcatap:applicableLegislation`

> [!NOTE]
> The catalogue acts as the entry point for discovery and aggregation.

### Dataset (`dcat:Dataset`)

This is the central entity of the model and represents a conceptual collection of data.

**Mandatory properties**
- `dct:title`
- `dct:description`

Without these, the dataset does not meet DCAT-AP mandatory requirements.

**Recommended properties**
- `dcat:distribution`
- `dct:publisher`
- `dcat:keyword`
- `dcat:theme`
- `dct:spatial`
- `dct:temporal`
- `dcat:contactPoint`

These enable effective interoperability between catalogues.

**Optional properties**
- Versioning (`dcat:version`, `dcat:hasVersion`)
- Identification (`dct:identifier`, `adms:identifier`)
- Provenance (`dct:provenance`)
- Qualified relations (`dcat:qualifiedRelation`)
- Spatial and temporal resolution
- Applicable legislation

> [!NOTE]
> The dataset defines the semantic richness and meaning of the data resource.

### Distribution (`dcat:Distribution`)

Represents a specific means of accessing a dataset.  
A dataset may have multiple distributions.

**Mandatory property**
- `dcat:accessURL`

**Recommended properties**
- `dct:description`
- `dct:format`
- `dct:license`
- `dcatap:availability`

**Optional properties**
- `dcat:downloadURL`
- `dcat:mediaType`
- `dcat:byteSize`
- `spdx:checksum`
- `dcat:compressFormat`
- `dcat:packageFormat`
- `odrl:hasPolicy`
- `dcat:accessService`

> [!NOTE]
> Distributions describe both technical access and usage conditions.

### Data Service (`dcat:DataService`)

Describes a service that provides dynamic access to data.

**Mandatory**
- `dcat:endpointURL`
- `dct:title`

**Recommended**
- `dcat:servesDataset`
- `dct:publisher`
- `dcat:contactPoint`
- `dcat:endpointDescription`
- `dct:conformsTo`

> [!NOTE]
> Data services are used to model APIs and dynamic access endpoints.

### Dataset Series (`dcat:DatasetSeries`)

Groups datasets that are temporally related.

**Mandatory**
- `dct:title`
- `dct:description`

## 4. Property Model and Cardinalities

DCAT-AP defines different levels of obligation:

- **Mandatory** → minimum cardinality 1  
- **Recommended** → strongly recommended  
- **Optional** → may be omitted  
- **Empty** → class without mandatory properties  

> [!IMPORTANT]
> These constraints are formally defined and validated through DCAT-AP SHACL shapes.

## 5. Value Representation Constraints

Certain properties follow strict value representation rules:

- `dct:spatial`
- `dct:format`
- `dct:conformsTo`

These properties must be expressed as:

- IRIs (preferred), or  
- structured nodes (blank nodes)  

Literal values are not used.

These constraints are enforced by DCAT-AP SHACL validation rules.

> [!IMPORTANT]
> Violations of these constraints result in SHACL validation errors such as *BlankNodeOrIRI*.

## 6. Auxiliary Classes

These classes structure more complex information.

### Agent (`foaf:Agent`)
Mandatory: `foaf:name`

### Identifier (`adms:Identifier`)
Mandatory: `skos:notation`

### PeriodOfTime (`dct:PeriodOfTime`)
Recommended: `dcat:startDate`, `dcat:endDate`

### Location (`dct:Location`)
Recommended: `dcat:bbox`, `dcat:centroid`

### Relationship (`dcat:Relationship`)
Mandatory: `dcat:hadRole`, `dct:relation`

### Checksum (`spdx:Checksum`)
Mandatory: algorithm and checksum value

## 7. Complementary Vocabularies

DCAT-AP reuses established RDF vocabularies to guarantee semantic interoperability.

| Vocabulary | Purpose | Key Elements |
| :--- | :--- | :--- |
| **Dublin Core (DCTERMS)** | Descriptive metadata backbone | `dct:title`, `dct:description`, `dct:publisher`, `dct:spatial`, `dct:temporal` |
| **FOAF** | Description of agents and documents | `foaf:Agent`, `foaf:name`, `foaf:homepage` |
| **SKOS** | Controlled vocabularies and taxonomies | `skos:Concept`, `skos:prefLabel`, `skos:notation` |
| **PROV-O** | Provenance and traceability | `prov:Activity`, `prov:Attribution`, `prov:wasGeneratedBy` |
| **ODRL** | Usage policies and access conditions | `odrl:Policy`, `odrl:hasPolicy` |
| **SPDX** | Data integrity verification | `spdx:Checksum`, `spdx:algorithm`, `spdx:checksumValue` |
| **ADMS** | Identifier management and lifecycle metadata | `adms:Identifier`, `adms:status`, `adms:versionNotes` |
| **ELI** | Legal resources and legislation | `eli:LegalResource` |
| **VCARD** | Contact information | `vcard:Kind`, `vcard:fn`, `vcard:hasEmail` |
| **LOCN** | Geospatial representation | `locn:Geometry`, `dcat:bbox`, `dcat:centroid` |
| **OWL-Time** | Temporal modeling | `time:hasBeginning`, `time:hasEnd` |

> [!NOTE]
> The reuse of these vocabularies ensures alignment with established semantic standards and avoids duplication.

## 8. RDF and Validation Model

DCAT-AP is fully RDF-based:

- based on triples (subject–predicate–object)  
- based on global IRIs  
- database-independent  
- validatable via SHACL  

It can be serialized in:

- JSON-LD  
- Turtle  
- RDF/XML  
- N-Triples  

The semantics remain identical across all serializations.

## 9. Architectural Outcome

DCAT-AP 3.0 defines a modular semantic framework for describing and exchanging dataset metadata across European data infrastructures. It enables consistent representation and interlinking of datasets, distributions and services using RDF.

This approach ensures interoperability between catalogues, supports integration with external systems, and allows automated validation through SHACL, while relying on established standards for long-term reuse and sustainability.
