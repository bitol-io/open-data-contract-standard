# Available third-party solutions & support

## Software vendors & package

Vendors who natively support ODCS (Open Data Contract Standard).

A non-exhaustive, alphabetical list of organizations offering solutions natively compatible with ODCS, such as data catalogs, data quality platforms, security tools, and more.

* [Actian Data Intelligence Platform](https://www.actian.com/data-intelligence/platform/) - A cloud-native, AI-ready solution that helps organizations discover, understand, trust, and activate their enterprise data assets at scale through intelligent metadata, governance, cataloging, and data marketplace capabilities.
* [Classifyre](https://www.classifyre.com) - Open-source (Apache-2.0), self-hosted data governance platform with native [ODCS and ODPS support](https://docs.classifyre.com/data-products/odps-and-contracts/). Exports an ODCS v3.2.0 contract for every output port of a data product, with schema, classifications, quality rules and SLAs, checked against the official JSON Schema.
* [Client First Technologies](https://cftechnologiesllc.com/) - Technology solutions firm specializing in data analytics, digital solutions, enterprise IT, and healthcare optimization.
* [Collate](https://docs.getcollate.io/api-reference/data-contracts/odcs#import-from-odcs) - Managed cloud service built on the open-source [OpenMetadata](https://docs.open-metadata.org/latest/api-reference/data-contracts/odcs#import-from-odcs) platform for unified metadata management, data discovery, observability, and governance.
* [CsvPath Framework](https://www.csvpath.org) - Open-source Edge Data Governance enterprise ingestion point data firewall supporting ODCS as a core data validation language
* [Databricks Ontos](https://marketplace.databricks.com/details/8c582cfa-4c6b-4fdc-93a2-f63b35d93906/Databricks_Ontos) - Governance and metadata management application using ODCS and ODPS as the core standards for data contracts and data products
* [Data Caterer](https://data.catering/latest/docs/guide/data-source/metadata/open-data-contract-standard/) - Test data management tool using data contracts as a metadata source
* [Data Contract CLI](https://cli.datacontract.com) - Open Source tooling for ODCS data contracts. Supports data contract linting, testing against all popular databases, and has imports and exports for all popular schema formats and html.
* [Data Contract Editor](https://editor.datacontract.com) - Open Source editor for ODCS data contracts. Integrates with Data Contract CLI.
* [DataContractGate](https://datacontractgate.com) - Enforces ODCS data contracts at ingestion, with validation, quarantine and replay.
* [Data Contract Manager](https://datacontract-manager.com) - Professional data contract management tool with Data Marketplace, Access Management, and Data Governance AI.
* [Data Contract Playground](https://data-catering.github.io/data-contract-playground/) - Playground site for creating, exporting, and validating data contracts.
* [DataVow](https://github.com/ludovicschmetz-stack/datavow) - Open-source CLI for ODCS v3.1 data contract enforcement with DuckDB validation, dbt test sync, GitHub Action, and Vow Score reporting
* [DQC.ai | DQ PLATFORM](https://www.dqc.ai/dqc-platform) - [Enhancing Data Quality with ODCS: A Standard Ensured by the DQ Platform](https://www.dqc.ai/post/enhancing-data-quality-with-odcs-a-standard-ensured-by-the-dq-platform).
* [DQX by Databricks Labs](https://github.com/databrickslabs/dqx) - Open Source data quality framework for PySpark on streaming and standard DataFrames. Generates checks natively from ODCS contracts, including `type: custom` with `engine: dqx`.
* [Egeria](https://egeria-project.org/features/digital-product-management/overview/) - Open-source open metadata and governance platform from LF AI & Data. Its Bitol integration connectors receive, store and publish ODCS data contracts, alongside ODPS data products.
* [Enkinex ODCS](https://odcs.enkinex.org) - Open-source KCL library for writing data governance as code. Provides modular, typed ODCS schemas (common, catalog, contract, iam, quality, server) with constraints, two-way
  validation, and YAML export.
* [Entropy Data](https://www.entropy-data.com) - Data Product Marketplace built on Data Contracts. Allows contract-first development of data products.
* [FluenBox](https://www.fluenbox.com) - Data maturity platform built natively on ODCS and ODPS. Teams author independently versioned ODCS data contracts, with data quality checks defined and run in ODCS format, and link them to the ODPS data products that publish them. FluenBox scores each data product on a five-level maturity scale against recognized data governance frameworks and shows where it falls short, with a business glossary, RACI-based ownership and audited approval workflows built in. Available as SaaS or self-hosted.
* [FLUID Forge](https://github.com/Agenticstiger/forge-cli) - Open-source Python CLI for authoring, planning, and applying data contracts. Bidirectional ODCS v3.1.0 import/export, Bitol ODPS product wrapper (v1.0.0, and v1.1.0 on request) with per-port contractId linking, native cloud apply (AWS Glue, BigQuery, Snowflake), and Data Mesh Manager publish.
* [IBM](https://www.ibm.com/) - Supports [data contracts](https://www.ibm.com/docs/en/announcements/watsonxdata-intelligence-v23-introduces-support-openlineage-natural-language-sql-functionality-open-data-contracts), aligned with the Open Data Contract Standard, via its data & AI platform, watsonx 
* [jgp.ai Cloud Services](https://medium.com/data-mesh-learning/so-you-want-to-work-with-data-contracts-and-data-products-03e86f099710) - A set of services to create, archive, validate, and operationalize data contracts.
* [Meta Analysis](https://www.meta-analysis.fr/en/home/) - Governance repository & Data Catalog, supports ODCS via a [flexible metamodel and open API](https://www.meta-analysis.fr/en/article-en/open-data-contract-standard-adoption/).
* [odcr – Open Data Contract Runtime](https://github.com/sulfibashy/odcr) - Open-source runtime (Apache-2.0) that enforces ODCS v3 contracts where data lands: batch, CDC, streaming (Kafka, Event Hubs) and files, on 27 platforms. Quality rules, freshness from slaProperties, source-to-target reconciliation, observe mode, and Airflow / Dagster / Prefect integrations.
* [odcs-skills](https://github.com/jtouley/odcs-skills) - Open-source Agent Skills (Apache-2.0) that teach AI coding agents to write, validate and fix ODCS v3.2.0 data contracts. Includes a validator that names the real cause of a schema error, and a skill that builds the `context` block by interviewing the data's owner.
* [Open Data Contract Standard (Python)](https://pypi.org/project/open-data-contract-standard/) - Python package to read and write YAML files using the Open Data Contract Standard.
* [Open Data Contract Standard (Excel Template)](https://github.com/datacontract/open-data-contract-standard-excel-template) - Excel Template for the Open Data Contract Standard.
* [OpenDQV Cloud](https://opendqv.com) - Managed write-time validation: checks each record against a data contract before it is written, with observation mode before enforcement and a hash-chained audit trail. Imports and exports ODCS v3.2.0. Built on the open-source [OpenDQV Core](https://github.com/OpenDQV/OpenDQV) (MIT).
* [vowl](https://github.com/govtech-data-practice/vowl) - Python validation engine for ODCS data contracts with auto-generated checks, server-side SQL execution via Ibis, and cross-database validation.
* [Witboost](https://witboost.com) - Support ODCS as a data contract definition through [open source template](https://github.com/agile-lab-dev/witboost-bitol-data-contract-template).

## Service providers

* [AbeaData](https://abeadata.com) - Consulting & training on data contracts.
* [ACA Group](https://acagroup.be/en/services/data-mesh/) - Data Mesh, Data Product, Data Contracts expert consultancy.
* [AgileLab](https://www.agilelab.it) Data consulting firm helping enterprise customers adopt data contracts.
* [Andrew Jones](https://andrew-jones.com) Independant consulting & training on data contracts.
