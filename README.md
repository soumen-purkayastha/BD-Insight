# BD Insight

**Bangladesh Market Intelligence Platform**  
*Making sense of complex market data.*

Designed & developed by **Soumen Purkayastha**.

**Release status:** owner-approved aggregate-only release contents. Repository visibility and cloud deployment are separate decisions; this record does not establish a live website. The private analytical workspace is a separate project and is not included here.

## What BD Insight does

BD Insight makes a historical Bangladesh retail distribution dataset easier to understand through documented, validated descriptive statistics. It distinguishes source structure, exact recorded identifiers, linkage, and completeness rather than inferring commercial outcomes from incomplete evidence.

| Verified snapshot measure | Result |
| --- | ---: |
| Logical source records across three tables | 1,686,654 |
| Distinct recorded shop codes | 832,881 |
| Target records linked by exact nonblank key | 832,881 / 853,731 (97.56%) |
| Shop codes with all 18 matched target fields finite | 714,225 / 832,881 (85.75%) |
| Globally in-range coordinate pairs | 719,817 / 832,881 (86.42%) |
| Validated aggregate metric definitions | 31 |

Source records are mixed-grain rows, not distinct businesses. Recorded shop codes are not confirmed unique real-world outlets. Percentages are rounded for display, and each uses its own denominator.

## Explore the dashboard

| Page | What it provides |
| --- | --- |
| Overview | Source composition, evidence coverage, source inventory explorer |
| Retail Network & Catalogue | Exact-key linkage, independent catalogue counts, matched target-data composition |
| Data Quality | Blank cells, coordinate evidence, field completeness and source explorer |
| Methodology | Dataset provenance, searchable definitions, numerators, denominators and limitations |

Seven interactive charts support appropriate sorting, filtering, count/rate views or field selection. The independent Total field is not treated as a mapped product. Controls persist across pages; reset buttons restore defaults. Chart filters do not alter global KPIs, and source explorer filters affect only that explorer. Light, Dark and System appearances are available.

## Architecture and trust boundary

```mermaid
flowchart TD
    A[Original CSV sources] --> B[Structural and numeric validation]
    B --> C[DuckDB staging tables]
    C --> D[Verified aggregate calculations]
    D --> E[Private dashboard loader]
    E --> F[Private Streamlit and Plotly dashboard]
    D --> G[Approved aggregate projection]
    G --> H[Separate JSON artifact and candidate approval record]
    H --> I[Strict aggregate validator]
    I --> J[Aggregate-only Streamlit and Plotly dashboard]
```

**Private research workspace (not distributed here):** Python, DuckDB, pandas, Streamlit and Plotly support the local workflow. The three original CSVs are preserved; staging keeps exact source strings and row order rather than silently imputing or deduplicating. Validation checks structure, numeric presence, key relationships and metric lineage. The local dashboard verifies its pinned source, database and report inputs before rendering. Its original publication authorization remains false.

**Aggregate-only edition (this candidate):** the separate artifact contains approved counts, rates, definitions, aggregate diagnostics and provenance. The validator checks the content digest, candidate approval record, exact schema, numeric constraints and cross-field consistency. A digest detects content changes; it is not legal authorization. The UI receives validated aggregates only. The candidate does not require the original CSVs, DuckDB, private reports or access to individual records.

## Run the aggregate edition locally

Use a compatible Python environment. The tested Windows runtime was Python 3.14.0, Streamlit 1.67.0 and Plotly 7.2.0. From the candidate root, a fresh environment can be prepared with the following commands (dependency installation is an instruction for future users, not part of the current owner audit):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -B -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
```

Open `http://127.0.0.1:8502`; stop with Ctrl+C. Do not add raw files or modify the pinned aggregate artifact to experiment. The dependency pins specify the direct packages; the complete Linux/cloud dependency closure and deployment have not been verified.

## Private edition setup (existing authorized workspace only)

The private workspace is not reconstructed by this repository. Its separately maintained source register identifies the three original CSVs (`product_info.csv`, `product_target_for_shop.csv`, `shop_info_with_geo.csv`) and the dataset version. Obtain sources from the original [Mendeley record](https://data.mendeley.com/datasets/mgzvngzng2/1) in accordance with its licence and applicable privacy restrictions. In the existing private workspace, source files reside in `data/raw`, with the verified database in `data/processed` and evidence in `data/reports`. A compatible environment, the exact approved snapshot, and the private validation reports are prerequisites; downloading the CSVs alone does not recreate the verified baseline.

For an already prepared private workspace, from its root:

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -B -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

The private application is not a public entry point. Do not transfer its history, database or reports into the aggregate edition.

## Verification evidence

| Scope | Observed result |
| --- | --- |
| Private Day 6 pre-commit regression audit | 131/131 passed |
| Private Day 7 resume audit | 131/131 passed |
| Aggregate candidate after final footer refinement | 12/12 passed (9 data/chart/control, 3 Streamlit AppTest) |
| Default public page/appearance combinations | 12; 21 chart instances across three modes |
| Public vs. private aggregate reconciliation | All 31 metric values and included metadata, inventory and relationship values matched |
| Additional UI checks | Source selection/reset, share view, empty field selection/reset; safe synthetic failure and recovery |
| Local browser review | Owner confirmed all four pages, both sorting directions, Dark/System modes, prompt disappearance and final footer |

Tests cover invalid, missing and tampered aggregate inputs, unknown fields, duplicate keys, nonfinite values, arithmetic checks, sorting and representative control interactions. AppTest does not establish pixel-level rendering, accessibility certification or security certification.

### Measured chart-generation optimization (private Day 6)

The chart engine avoids building default figures that will be replaced by filtered figures. Five timed samples per workload, after warm-up, on the private Windows workspace:

| Workload | Before median | After median |
| --- | ---: | ---: |
| Multiple active filters | 47.392 ms | 27.312 ms |
| Total disabled | 31.854 ms | 25.536 ms |
| Default charts | 26.331 ms | 28.918 ms |

The multiple-filter median fell 42.37%; the default median increased. These are historical chart-generation timings, not a public candidate benchmark or an end-to-end browser speedup. No final Lighthouse rerun or formal accessibility assessment was performed.

## Data provenance, interpretation and licensing

Source: **Comprehensive Retail Network Dataset of Bangladesh**, version 1, Mendeley Data, 7 April 2025. Contributors: Md Mahmudul Hasan Shahin, Jannatul Ferdous Swarna and Dewan Farid. Reported collection: February 2022–October 2024.

- [Dataset DOI](https://doi.org/10.17632/mgzvngzng2.1) and [related research article](https://doi.org/10.1016/j.dib.2025.112326).
- Original data and derived aggregate material: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include independent validation, aggregate calculation and projection, with percentages rounded for presentation. See [full attribution](DATA_ATTRIBUTION.md).
- Original application software: [MIT licence](LICENSE). Third-party dependencies retain their own licences; see [third-party notices](THIRD_PARTY_NOTICES.md), which records the 35-package Windows inventory and upstream licence checks; deployed Linux and bundled-component notice review remain pending.

BD Insight is independent and does not claim author or institutional endorsement. This is a historical distribution-network snapshot, not a live market feed or a national census. Source coverage and published categories are not necessarily identical. Numeric completeness is not economic validity; coordinate bounds do not verify geographic membership or accuracy. Product-field mappings, target units and commercial performance are unverified. Sales, revenue, profit, market share, target sums, price aggregates and regional business counts are not supported. No raw records, individual identifiers or exact coordinates are distributed by this candidate.

## Maintenance and release boundary

The aggregate edition deliberately excludes row-level exploration, raw exports and arbitrary data uploads. Updating the snapshot requires renewed source, validation and disclosure review; do not bypass the validator. Some visual refinements rely on Streamlit frontend structure and should be retested after upgrades. Page transitions may be abrupt. The local privacy settings are not a guarantee of cloud privacy; hosting configuration, telemetry, dependency licences and actual Linux runtime compatibility require separate release review.

See [release scope](docs/RELEASE_SCOPE.md). The owner approved the aggregate-only release contents and the final release commit and push to the existing private repository. Public repository visibility and website deployment require separate decisions. The aggregate JSON remains the immutable extraction-time artifact, not a live deployment-status record. No live URL or search-ranking claim is made. Actual screenshots may be added only after their disclosure review and approval.
