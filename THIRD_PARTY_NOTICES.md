# Third-party notices and dependency inventory

BD Insight's original application code is MIT-licensed. Dataset-derived material is attributed separately under CC BY 4.0 in [DATA_ATTRIBUTION.md](DATA_ATTRIBUTION.md). This repository does not vendor third-party package source code, binaries, fonts or assets. Dependencies are installed separately by the runtime; their licences and copyright notices remain applicable. The project licence does not replace them. Do not remove notices from installed or redistributed packages or bundled frontend assets.

## Direct dependencies and resolved metadata flags

| Package | Version | Licence | Version-specific upstream reference |
| --- | --- | --- | --- |
| Streamlit | 1.67.0 | Apache-2.0 | [Release licence](https://github.com/streamlit/streamlit/blob/1.67.0/LICENSE), [PyPI](https://pypi.org/project/streamlit/1.67.0/) |
| Plotly.py | 7.2.0 | MIT | [PyPI release](https://pypi.org/project/plotly/7.2.0/) |
| Vega-Altair (transitive) | 6.3.0 | BSD-3-Clause | [Release licence](https://github.com/vega/altair/blob/v6.3.0/LICENSE), [PyPI](https://pypi.org/project/altair/6.3.0/) |

The Windows audit on 3 December 2026 reported unclassified Altair metadata and no detected standalone Streamlit licence/notice file in its installed distribution inventory. The version-specific upstream licence sources resolve those licence-identification questions, not the completeness of packaged notices. Follow the upstream notices, including any bundled-component or attribution obligations. No endorsement by the dependency authors is implied.

## Observed Windows runtime closure (35 packages)

The following inventory records installed metadata from the final local audit. For Altair and Streamlit, the labels above are supported by upstream sources. Other labels are reported metadata, not independently audited legal conclusions. Counts describe detected existing licence/notice paths, not a certification that every required notice was found. Version links are locators for reviewing the corresponding package, not proof that every linked package was independently inspected.

| Distribution | Version / package reference | Licence label | Existing / detected files |
| --- | --- | --- | --- |
| altair | [6.3.0](https://pypi.org/project/altair/6.3.0/) | BSD-3-Clause | 1/1 |
| anyio | [4.16.0](https://pypi.org/project/anyio/4.16.0/) | MIT | 1/1 |
| attrs | [26.1.0](https://pypi.org/project/attrs/26.1.0/) | MIT | 1/1 |
| certifi | [2026.11.20](https://pypi.org/project/certifi/2026.11.20/) | MPL-2.0 | 1/1 |
| charset-normalizer | [3.5.3](https://pypi.org/project/charset-normalizer/3.5.3/) | MIT | 1/1 |
| click | [8.5.1](https://pypi.org/project/click/8.5.1/) | BSD-3-Clause | 1/1 |
| h11 | [0.16.0](https://pypi.org/project/h11/0.16.0/) | MIT | 1/1 |
| idna | [3.20](https://pypi.org/project/idna/3.20/) | BSD-3-Clause | 1/1 |
| itsdangerous | [2.2.0](https://pypi.org/project/itsdangerous/2.2.0/) | BSD License | 1/1 |
| jinja2 | [3.1.6](https://pypi.org/project/jinja2/3.1.6/) | BSD License | 1/1 |
| jsonschema | [4.26.0](https://pypi.org/project/jsonschema/4.26.0/) | MIT | 1/1 |
| jsonschema-specifications | [2025.9.1](https://pypi.org/project/jsonschema-specifications/2025.9.1/) | MIT | 1/1 |
| markupsafe | [3.0.4](https://pypi.org/project/markupsafe/3.0.4/) | BSD-3-Clause | 1/1 |
| narwhals | [2.30.0](https://pypi.org/project/narwhals/2.30.0/) | MIT | 1/1 |
| numpy | [2.5.5](https://pypi.org/project/numpy/2.5.5/) | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | 19/19 |
| packaging | [26.4](https://pypi.org/project/packaging/26.4/) | Apache-2.0 OR BSD-2-Clause | 3/3 |
| pandas | [3.1.2](https://pypi.org/project/pandas/3.1.2/) | BSD-3-Clause | 4/4 |
| pillow | [13.0.0](https://pypi.org/project/pillow/13.0.0/) | MIT-CMU | 1/1 |
| plotly | [7.2.0](https://pypi.org/project/plotly/7.2.0/) | MIT | 1/1 |
| protobuf | [7.36.2](https://pypi.org/project/protobuf/7.36.2/) | 3-Clause BSD License | 1/1 |
| pyarrow | [26.0.1](https://pypi.org/project/pyarrow/26.0.1/) | Apache-2.0 | 2/2 |
| pydeck | [0.9.3](https://pypi.org/project/pydeck/0.9.3/) | Apache License 2.0 | 1/1 |
| python-dateutil | [4.0.0](https://pypi.org/project/python-dateutil/4.0.0/) | BSD-3-Clause | 1/1 |
| python-multipart | [0.0.34](https://pypi.org/project/python-multipart/0.0.34/) | Apache-2.0 | 1/1 |
| referencing | [0.37.0](https://pypi.org/project/referencing/0.37.0/) | MIT | 1/1 |
| requests | [2.34.2](https://pypi.org/project/requests/2.34.2/) | Apache-2.0 | 2/2 |
| rpds-py | [2026.9.1](https://pypi.org/project/rpds-py/2026.9.1/) | MIT | 1/1 |
| starlette | [1.10.0](https://pypi.org/project/starlette/1.10.0/) | BSD-3-Clause | 1/1 |
| streamlit | [1.67.0](https://pypi.org/project/streamlit/1.67.0/) | Apache-2.0 | 0/0 |
| typing-extensions | [4.16.0](https://pypi.org/project/typing-extensions/4.16.0/) | PSF-2.0 | 1/1 |
| tzdata | [2026.6](https://pypi.org/project/tzdata/2026.6/) | Apache-2.0 | 2/2 |
| urllib3 | [2.8.0](https://pypi.org/project/urllib3/2.8.0/) | MIT | 1/1 |
| uvicorn | [0.55.0](https://pypi.org/project/uvicorn/0.55.0/) | BSD-3-Clause | 1/1 |
| watchdog | [7.1.1](https://pypi.org/project/watchdog/7.1.1/) | Apache-2.0 | 2/2 |
| websockets | [17.4](https://pypi.org/project/websockets/17.4/) | BSD-3-Clause | 1/1 |

## Hosting and redistribution boundary

The runtime requirements pin the two direct packages; transitive versions and platform-specific binaries may differ on Linux. This inventory is not a Linux lock file. Before making the hosted site public, inspect its actual dependency resolution and applicable package and frontend notices, preserve upstream notices, and resolve any discrepancies. If distributing package binaries or bundled third-party assets separately, review the corresponding redistribution requirements, including source/notice obligations where applicable. The presence of permissive licences in the local inventory is not a blanket legal clearance. No raw data or third-party package files are included in this repository. No cloud runtime or public deployment is claimed here.
