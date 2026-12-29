<!--
Copyright 2026 The Bitol Contributors
SPDX-License-Identifier: Apache-2.0
-->

# ODCS JSON Schema — Versioning

This directory holds every published version of the Open Data Contract Standard (ODCS) JSON Schema.

If you want files to be auto-detected as ODCS, name them with the `.odcs.yaml` extension (e.g., `my-big-data.odcs.yaml`).

## File-naming policy

Three flavours of files coexist in this folder:

### 1. `odcs-json-schema-latest.json` — bleeding edge

Always tracks the **latest version of the standard, no questions asked**. May change at any time. Suitable for:

- Local IDE validation while you follow the most recent specification work
- Quickly testing whether your tooling stays compatible with upcoming releases

Not suitable for production pinning — its content can shift under you.

### 2. `odcs-json-schema-vX.Y.Z.json` — rolling minor latest

Always tracks the **latest version of the `vX.Y.Z` line**. The major+minor+patch in the filename is fixed; the file's content may receive **silent updates** as bug fixes, regex tightenings, typo corrections, or clarifying defaults are merged into that release line.

Examples:

- `odcs-json-schema-v3.1.0.json` — latest of the v3.1.0 line (silent bug-fix updates roll forward into this file).
- `odcs-json-schema-v3.2.0.json` — latest of the v3.2.0 line.
- `odcs-json-schema-v3.0.2.json` / `odcs-json-schema-v3.0.2-strict.json` — latest of the v3.0.2 line.

This is the right file for most consumers who want to validate against "ODCS v3.1.0" without caring whether a typo in a regex was fixed last Tuesday. It is **not byte-stable** across time.

### 3. `odcs-json-schema-vX.Y.Z-YYYYMMDD.json` — dated snapshot

A **frozen** snapshot of `odcs-json-schema-vX.Y.Z.json` as it stood on the date `YYYYMMDD` (UTC committer date). Contents will never change after publication. Suitable for:

- Reproducible CI pipelines
- Compliance/auditing scenarios where the exact validator must be archived alongside the contract
- Bisecting validation differences across schema iterations

Each modification of `odcs-json-schema-vX.Y.Z.json` produces a new dated snapshot. Multiple commits on the same day collapse into a single snapshot reflecting the **last commit of that day**.

This convention was introduced with **ODCS v3.2.0** and applied **retroactively to v3.1.0**. Earlier ODCS lines (`v3.0.x`, `v2.2.x`) are not back-filled.

### Retention

Dated snapshots split into two phases for a given minor line:

- **Pre-release** — snapshots dated *before* the release date of `vX.Y.Z`. These capture working drafts during development.
- **Post-release** — the snapshot dated on the release date of `vX.Y.Z` and every snapshot dated after it. These capture silent fixes that landed in the rolling `odcs-json-schema-vX.Y.Z.json` after the version shipped.

The retention rule:

1. **At the release of `vX.Y.Z`**, all pre-release snapshots for that line are pruned down to a **single snapshot — the one immediately preceding the release date**. Earlier pre-release iteration snapshots are deleted.
2. **Post-release snapshots are kept indefinitely.** They document the silent-fix history of the rolling minor file and are the right pin for downstream consumers who need byte-stable validation across silent updates.
3. The rolling `odcs-json-schema-vX.Y.Z.json` file itself is never deleted.

Rationale: post-release snapshots are the only way to recover the exact state of a "silent fix" iteration after the rolling file moves on.

## Recommended consumption

| Use case                                      | Recommended file                                            |
| --------------------------------------------- | ----------------------------------------------------------- |
| IDE schema hint while authoring contracts     | `odcs-json-schema-latest.json`                              |
| CI validation against the standard you target | `odcs-json-schema-v<X.Y.Z>.json`                            |
| Reproducible audit / regulated environment    | `odcs-json-schema-v<X.Y.Z>-YYYYMMDD.json`                   |
| Migrating from one minor version to the next  | Diff two `vX.Y.Z` files, or use `src/script/schema-diff.sh` |

## How dated snapshots are produced

After every change merged into `dev` that touches `odcs-json-schema-vX.Y.Z.json`, a snapshot named `odcs-json-schema-vX.Y.Z-YYYYMMDD.json` is committed alongside it. If a snapshot for the same day already exists, it is overwritten in place (i.e., the snapshot for a given day always reflects the last commit of that day in `dev`).

Past snapshots (before this policy was introduced) were back-filled from git history — for each day the v3.1.0 schema changed, the file content of the last commit of that day was extracted and committed as a dated snapshot.

## Snapshot changelog

Concise summary of what changed between each retained dated snapshot.

### v3.1.0 line

| Date       | Notes                                                                                                                                                                        |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2025-12-05 | Pre-release pin — final development state immediately before the 2025-12-08 v3.1.0 release.                                                                                  |
| 2025-12-08 | **Initial v3.1.0 release** (also incorporates the `AthenaServer` → `ApiServer` title rename that landed on `dev`).                                                           |
| 2025-12-29 | Server-specific `required` lists dropped (API `location`, Athena `stagingDir`/`schema`) so individual server fields can be optional. Server title reverts to `AthenaServer`. |
| 2026-02-25 | Shorthand reference regex relaxed to allow more than two segments (e.g., `a.b.c.d` is now valid).                                                                            |
| 2026-04-15 | Athena server: `stagingDir` made optional; new optional `workgroup` field added.                                                                                             |
| 2026-04-29 | Athena changes from 2026-04-15 reverted out of the v3.1.0 line to keep it stable; same changes are carried forward in `latest` and `v3.2.0` instead.                         |
| 2026-05-05 | `dataProduct` marked `deprecated: true` (description: "DEPRECATED since v3.1.0."). Cut on `dev-v3.2.0`, whose copy of the rolling file lagged `dev`: this snapshot lacks the 2026-02-25 shorthand relaxation and titles `ApiServer` as `AthenaServer`. |
| 2026-06-16 | `ShorthandReference` regex relaxed to allow dashes in name segments. |
| 2026-07-01 | `dataProduct` deprecation (see 2026-05-05) reaches the rolling file on `dev` with the `dev-v3.2.0` merge, on top of every earlier change. |
| 2026-09-08 | `StableId` and the id segments of `FullyQualifiedReference` widened to match RFC-0026a, which denies only `.` `#` `/` `\` `@` `!` `%` `&` `^` (and, editorially, whitespace) rather than allowing only `[A-Za-z0-9_-]`. Colon-bearing ids such as `fdir:ISU:TAD` and `urn:uuid:…` now validate. |
| 2026-10-29 | `DataQualityOperators` switched from `oneOf` to `anyOf`, so a `library` or `sql` rule may combine several operators (e.g., `mustBeGreaterThan` with `mustBeLessThan`); at least one operator is still required and each must be valid. |

### v3.2.0 line

| Date       | Notes |
| ---------- | ----- |
| 2026-08-28 | Pre-release pin — final development state immediately before the 2026-09-08 v3.2.0 release. |
| 2026-09-08 | **Initial v3.2.0 release** (also incorporates the same-day fixes: the `map` conditional applies only when `logicalType` is present (#324), `latest` made byte-identical to `v3.2.0` and enforced in CI, which also brings `deprecated: true` on `dataProduct` (#332), `StableId` and `FullyQualifiedReference` id segments widened to RFC-0026a (#334)). |
| 2026-10-29 | `DataQualityOperators` switched from `oneOf` to `anyOf`, so a `library` or `sql` rule may combine several operators (e.g., `mustBeGreaterThan` with `mustBeLessThan`); at least one operator is still required and each must be valid. |

## SchemaStore registration

ODCS is registered with [SchemaStore](https://github.com/SchemaStore/schemastore) so that editors like IntelliJ and VS Code recognise `.odcs.yaml` files automatically (see [PR 3868](https://github.com/SchemaStore/schemastore/pull/3868)).

When a new minor version of ODCS ships, open a PR against SchemaStore updating the `versions` map:

```json
{
  "name": "Open Data Contract Standard (ODCS)",
  "...": "...",
  "versions": {
    "<new_version>": "https://github.com/bitol-io/open-data-contract-standard/blob/main/schema/odcs-json-schema-<new_version>.json",
    "...": "..."
  }
}
```

Reference `odcs-json-schema-vX.Y.Z.json` (rolling minor latest) in SchemaStore — not the dated snapshots — so users transparently benefit from in-line bug fixes.

## Visual Studio Code Integration

The official documentation can be found [here](https://marketplace.visualstudio.com/items?itemName=redhat.vscode-yaml#associating-schemas). For the modeline and inline mechanism see that ressource. In the following the two options based on file name pattern bindings are explained.

The instructions below have those people in mind who are not familiar with schema validation mechanisms yet. Though the instructions are for Visual Studio Code incorporating validation JSONs within other IDEs or editors, which have a schema validation capability at all, should work in a similar sense. 

For Visual Studio Code the YAML extension from Red Hat must be installed in any case.

   <img src="images/VSCodeJSON_01_YAML_Extension.png" alt="Red Hat YAML extension" width="50%">

Then go to the settings tab of the YAML extension via the gear wheel and the 'Settings' menu point.

   <img src="images/VSCodeJSON_02_Settings_Menupoint.png" alt="Red Hat YAML extension - MenuSettings" width="50%">



### Option #1: Enable JSON Schema Store

1. Scroll down to 'Yaml > Schema Store: Enable' and activate the checkbox. If not already present put this URL https://www.schemastore.org/api/json/catalog.json into the field 'Yaml > Schema Store: Url'

   <img src="images/VSCodeJSON_03a_Settings_YAML_schemaStore01.png" alt="YAML settings schema store" width="50%"> 

2.  Open an ODCS YAML file. If everything works correctly the active schema valdiation is displayed in the status bar on the right hand side.

    <img src="images/VSCodeJSON_06_Statusbar.png" alt="VSC Statusbar" width="25%">
3. The lastest version of the schema is used by default. If you want to point to a specific version you must click on the entry in the status bar (see point 4). This will bring up a dropdown menu at the top. Within the dropdown click on the icon on the right hand side.

   <img src="images/VSCodeJSON_03a_Settings_YAML_schemaStore02.png" alt="Schema store - Schema selection step 1" width="50%"> 
    
4.   This will bring up a list which allows you to select a specific version.

     <img src="images/VSCodeJSON_03a_Settings_YAML_schemaStore03.png" alt="Schema store - Schema selection step 2" width="50%"> 

### Option #2: Use Yaml Schemas
   
1. Scroll down to 'Yaml: Schemas' and click on 'Edit in settings.json'.

   <img src="images/VSCodeJSON_03_Settings_YAML_before.png" alt="Settings tab_before" width="90%">
  
2. Within the 'settings.json' add this line into the 'yaml.schemas' object to point to the latest version of the json:

   ```json
   "yaml.schemas": {
               "https://raw.githubusercontent.com/bitol-io/open-data-contract-standard/main/schema/odcs-json-schema-latest.json": "*.odcs.yaml"
       },
   ```
   Note that the URL must point to the raw version of the file within GitHub.
  
   Alternatively you can link to a specific version of the json or store the desired json file locally and use the corresponding filepath instead of the URL. For more details about these and more options visit the [official documentation](https://marketplace.visualstudio.com/items?itemName=redhat.vscode-yaml#associating-schemas).

3. Save the changes to the 'settings.json'. In the settings tab in the section 'Yaml: Schemas' you should see the file binding now.

   <img src="images/VSCodeJSON_05_Settings_YAML_after.png" alt="Settings tab_after" width="90%">
  
4. Open an ODCS YAML file. If everything works correctly the active schema valdiation is displayed in the status bar on the right hand side.

   <img src="images/VSCodeJSON_06_Statusbar.png" alt="VSC_Statusbar" width="25%">
