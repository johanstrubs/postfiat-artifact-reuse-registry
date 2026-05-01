# Post Fiat Artifact Catalog

Source of truth: `artifacts.json`  
Generated from registry version `v1` on `2026-05-01`.

## Official Project Artifacts

### postfiatd
- `artifact_id`: `postfiatd`
- Type: `repository`
- Status: `active`
- Public URL: https://github.com/postfiatorg/postfiatd
- Repo URL: https://github.com/postfiatorg/postfiatd
- Maintainer: postfiatorg
- License: ISC
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Core Post Fiat validator and node daemon, forked from XRPL rippled and used to run the network.
- Inputs: Validator config files; Peer-to-peer network traffic; Ledger and consensus messages
- Outputs: XRPL-style JSON-RPC responses; Peer /crawl responses; Daemon logs; Built binaries
- APIs/endpoints: https://github.com/postfiatorg/postfiatd; https://<node-ip>:2559/crawl; Operator-configured JSON-RPC endpoints
- Upstream dependencies: XRPL/rippled codebase; C++ build toolchain; Validator host infrastructure
- Known downstream consumers: validator-history-service; dynamic-unl-scoring; pftvalidatorsuite; pft-reputation-scoring
- Portability: `portable` - It is already an XRPL-derived fork, so the operational patterns are reusable on similar validator networks.
- Local reproduction path: Clone the repository.; Read BUILD.md or DOCKER-BUILD.md for the supported build path.; Build from source or Docker and confirm a local server_info call works.
- Beginner task: Document the shortest local build path that ends with a working server_info response.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### PostFiat Validator History Service
- `artifact_id`: `validator-history-service`
- Type: `repository`
- Status: `active`
- Public URL: https://github.com/postfiatorg/validator-history-service
- Repo URL: https://github.com/postfiatorg/validator-history-service
- Maintainer: postfiatorg
- License: ISC
- Verification level: `run_path_documented`
- Last verified: `2026-05-01`
- Summary: Official service for ingesting, storing, and serving validator and topology data for Post Fiat networks.
- Inputs: Validator RPC data; Topology crawl data; PostgreSQL storage; Optional geo-IP sources
- Outputs: JSON API responses; Validator and topology datasets; Docker deployment configs
- APIs/endpoints: https://vhs.testnet.postfiat.org/v1/health; https://vhs.testnet.postfiat.org/v1/network/validators; https://vhs.testnet.postfiat.org/v1/network/topology/nodes
- Upstream dependencies: postfiatd or compatible admin RPC; PostgreSQL; Node.js toolchain
- Known downstream consumers: dynamic-unl-scoring; pft-reputation-scoring; Validator operators and researchers
- Portability: `portable` - It is a network data service adapted from the wider XRPL ecosystem and can be repointed at similar validator networks.
- Local reproduction path: Clone the repository.; Run docker compose -f scripts/docker-compose.devnet.yml up -d.; Check curl localhost:3000/v1/health.
- Beginner task: Bring the service up locally and verify that /v1/health and one validator-list endpoint respond.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Dynamic UNL Scoring
- `artifact_id`: `dynamic-unl-scoring`
- Type: `repository`
- Status: `experimental`
- Public URL: https://github.com/postfiatorg/dynamic-unl-scoring
- Repo URL: https://github.com/postfiatorg/dynamic-unl-scoring
- Maintainer: postfiatorg
- License: unknown
- Verification level: `run_path_documented`
- Last verified: `2026-05-01`
- Summary: Official scoring pipeline and research repo for AI-assisted validator scoring and deterministic replay.
- Inputs: VHS validator and topology data; ASN lookup data; Prompt templates; Open-weight LLM inference results
- Outputs: Scoring service JSON responses; Validator benchmark artifacts; Prompt and benchmark data; PostgreSQL-backed scoring records
- APIs/endpoints: https://github.com/postfiatorg/dynamic-unl-scoring; Local service health endpoint on port 8001 during development
- Upstream dependencies: validator-history-service; Docker and PostgreSQL; Modal-hosted LLM inference
- Known downstream consumers: Post Fiat validator benchmark research; Future signed validator list publication flows
- Portability: `xrpl-derived` - The scoring pattern is reusable for validator networks with similar telemetry, but the prompts and workflow are tuned for Post Fiat.
- Local reproduction path: Clone the repository.; Create a Python virtualenv and install requirements.txt.; Copy .env.example to .env and run docker compose up.; Verify curl http://localhost:8001/health.
- Beginner task: Run the health endpoint locally and document which environment variables are actually required for a minimal boot.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

## Community Operator Tools

### PFT Validator Suite
- `artifact_id`: `pftvalidatorsuite`
- Type: `repository`
- Status: `active`
- Public URL: https://github.com/jollydinger/pftvalidatorsuite
- Repo URL: https://github.com/jollydinger/pftvalidatorsuite
- Maintainer: jollydinger
- License: MIT
- Verification level: `run_path_documented`
- Last verified: `2026-05-01`
- Summary: Community operator toolkit containing a guided validator setup wizard and a health-check sidecar.
- Inputs: Validator server details; Local postfiatd admin RPC; Optional Discord or Slack webhook URLs
- Outputs: Next.js setup wizard pages; Containerized health-check alerts; JSON log events
- APIs/endpoints: https://jollydinger.com/pftvalidatorsetup/setup/; Containerized health-check output over logs and webhooks
- Upstream dependencies: postfiatd; Docker; Webhook providers such as Discord or Slack
- Known downstream consumers: Validator operators onboarding to Post Fiat; Community-maintained operator environments
- Portability: `xrpl-derived` - The sidecar and onboarding concepts are portable, but the commands, image tags, ports, and docs are Post Fiat-specific.
- Local reproduction path: Clone the repository.; Build the healthcheck container from healthcheck/.; Optionally open the live setup wizard and compare the steps with the repo docs.
- Beginner task: Run the health-check sidecar against a local test node and capture one health_summary log line.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Validator Local Preflight CLI
- `artifact_id`: `validator-local-preflight-cli`
- Type: `cli`
- Status: `active`
- Public URL: https://github.com/johanstrubs/validator-local-preflight-cli
- Repo URL: https://github.com/johanstrubs/validator-local-preflight-cli
- Maintainer: johanstrubs
- License: MIT
- Verification level: `run_path_documented`
- Last verified: `2026-05-01`
- Summary: Python CLI that runs local validator readiness checks and emits JSON plus a human-readable summary.
- Inputs: Local validator RPC endpoint; Optional validator domain; Optional upload endpoint; Optional local Docker state
- Outputs: JSON reports on stdout; Terminal summaries on stderr; Sample passing and failing JSON reports
- APIs/endpoints: https://github.com/johanstrubs/validator-local-preflight-cli
- Upstream dependencies: Python 3.11+; httpx; Local postfiatd RPC access
- Known downstream consumers: Validator operators validating setup before going live; Potential report-collection endpoints via --upload-url
- Portability: `xrpl-derived` - The CLI is written for Post Fiat conventions but many checks map cleanly to other XRPL-style validator deployments.
- Local reproduction path: Clone the repository.; Create a virtualenv and run pip install -e .; Run validator-preflight or validator-preflight --full against a local validator RPC.
- Beginner task: Run the CLI in --json-only mode and compare one passing or failing check against the documented remediation text.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=no`, `can_fork=yes`

## Community Infrastructure and Services

### PFT Reputation Scoring API
- `artifact_id`: `pft-reputation-scoring-api`
- Type: `api`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/api/scores
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public API that serves validator scores, methodology, history, and supporting data for the Post Fiat scoring stack.
- Inputs: VHS validator data; VHS topology data; Direct RPC and crawl probes; ASN enrichment data
- Outputs: JSON score feeds; Methodology JSON; History and trend JSON; SQLite-backed score history
- APIs/endpoints: https://dashboard.pftoligarchy.com/api/scores; https://dashboard.pftoligarchy.com/api/scores/history; https://dashboard.pftoligarchy.com/api/methodology; https://dashboard.pftoligarchy.com/health
- Upstream dependencies: validator-history-service; postfiatd crawl and RPC endpoints; ipinfo.io or equivalent ASN lookup
- Known downstream consumers: Validator leaderboard; Alerts flow; Other dashboard views and diagnostics
- Portability: `xrpl-derived` - The architecture is portable to similar validator networks if the data collectors and scoring weights are adjusted.
- Local reproduction path: Clone the repository.; Copy .env.example to .env.; Run docker compose up -d or start uvicorn app.main:app locally.; Open /api/scores and /api/methodology.
- Beginner task: Fetch /api/scores and identify one metric that could be graphed or reused in another tool.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Validator Leaderboard
- `artifact_id`: `validator-leaderboard`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/leaderboard
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public leaderboard that ranks validators by composite score with health indicators and metric breakdowns.
- Inputs: Latest score round JSON; Validator trend and enrichment metadata
- Outputs: HTML dashboard; Client-side table rendering; Score ranking views
- APIs/endpoints: https://dashboard.pftoligarchy.com/leaderboard; https://dashboard.pftoligarchy.com/api/scores
- Upstream dependencies: PFT Reputation Scoring API
- Known downstream consumers: Validator operators; Community observers linking to the live ranking
- Portability: `portable` - The leaderboard is a generic front end pattern that can be reused anywhere a score feed exists.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /leaderboard in a browser after the API is serving score data.
- Beginner task: Add one new sortable column or badge to the leaderboard without changing the underlying score API.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=no`, `can_fork=yes`

### Validator Alerts Subscription Tool
- `artifact_id`: `validator-alerts`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/alerts
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `url_verified`
- Last verified: `2026-05-01`
- Summary: Public subscription flow for daily validator scorecards and critical alerts delivered to Discord webhooks.
- Inputs: Validator public keys; Discord webhook URLs; Score and topology data from the scoring backend
- Outputs: HTML subscription UI; Webhook payloads; Subscription status records
- APIs/endpoints: https://dashboard.pftoligarchy.com/alerts; POST /api/alerts/subscribe; GET /api/alerts/status/{public_key}; POST /api/alerts/verify-node
- Upstream dependencies: PFT Reputation Scoring API; Discord webhooks
- Known downstream consumers: Validator operators who want push notifications
- Portability: `portable` - The alerting pattern is reusable, though the thresholds and messaging are currently tailored to Post Fiat operations.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /alerts and inspect the form behavior.; Use a test webhook only if you explicitly want to exercise the POST flow.
- Beginner task: Validate the client-side webhook URL checks and improve one help text block for first-time operators.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=no`, `can_fork=yes`

### Network Topology Map
- `artifact_id`: `network-topology-map`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/network
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public view of validator geographic and infrastructure distribution, including enrichment coverage.
- Inputs: Mapped validator topology data; Geo and ASN enrichment coverage
- Outputs: HTML dashboard; Topology JSON; Coverage summaries
- APIs/endpoints: https://dashboard.pftoligarchy.com/network; https://dashboard.pftoligarchy.com/api/network/topology
- Upstream dependencies: PFT Reputation Scoring API; Crawl, DNS, and topology enrichment data
- Known downstream consumers: Operators checking enrichment coverage and geographic spread
- Portability: `portable` - The map and coverage view can be reused for other validator networks once topology-to-identity mapping exists.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /network and compare the rendered coverage with /api/network/topology.
- Beginner task: Add one additional summary badge, such as mapped-versus-unmapped percentage, to the network view.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Readiness Checker
- `artifact_id`: `readiness-checker`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/readiness
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Validator readiness report that combines stored network data with DNS and .well-known attestation checks.
- Inputs: Validator public key; Stored score and topology data; DNS lookups; HTTPS .well-known attestation checks
- Outputs: HTML report; JSON readiness report
- APIs/endpoints: https://dashboard.pftoligarchy.com/readiness; GET /api/readiness/{public_key}
- Upstream dependencies: PFT Reputation Scoring API; Domain attestation format; Live DNS and HTTPS reachability
- Known downstream consumers: Validator operators checking setup quality before or after launch
- Portability: `xrpl-derived` - The report is tied to Post Fiat attestation conventions but the pattern is reusable for other validator ecosystems.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /readiness?validator=<public_key> or call /api/readiness/<public_key>.
- Beginner task: Test one validator through the readiness view and improve a remediation message that feels unclear.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Peer Analysis Tool
- `artifact_id`: `peer-analysis-tool`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/peers
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public peer analysis view for a validator, including peer composition and risk findings sourced from crawl data.
- Inputs: Validator public key; Stored topology data; Crawl-derived peer relationships
- Outputs: HTML analysis view; JSON peer report
- APIs/endpoints: https://dashboard.pftoligarchy.com/peers; GET /api/peers/{public_key}
- Upstream dependencies: PFT Reputation Scoring API; Crawl endpoint data
- Known downstream consumers: Operators investigating peering and rollout risk
- Portability: `xrpl-derived` - Peer and version analysis can be reused on networks that expose equivalent crawl or topology data.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /peers?validator=<public_key> or call /api/peers/<public_key>.
- Beginner task: Pick one validator and add a small UI explanation for one peer-risk finding that may confuse newcomers.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Incident Timeline
- `artifact_id`: `incident-timeline`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/incidents
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public incident history view for validator reliability events and recovery context across scoring rounds.
- Inputs: Stored incident records; Scoring round and validator history context
- Outputs: HTML timeline view; JSON incident list and detail responses
- APIs/endpoints: https://dashboard.pftoligarchy.com/incidents; https://dashboard.pftoligarchy.com/api/incidents
- Upstream dependencies: PFT Reputation Scoring API; Incident generation and persistence logic
- Known downstream consumers: Operators reviewing outages or disappearances; Contributors testing incident classification behavior
- Portability: `portable` - Incident timelines are broadly reusable when a scoring or monitoring system produces comparable event records.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /incidents or call /api/incidents to inspect the latest records.
- Beginner task: Improve one filter or empty-state message in the incident timeline after loading recent data.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Upgrades Tracker
- `artifact_id`: `upgrades-tracker`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/upgrades
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public rollout tracker showing latest observed validator version, adoption percentage, and lagging validators.
- Inputs: Observed server versions from scoring rounds and crawl data
- Outputs: HTML rollout dashboard; JSON upgrade adoption report
- APIs/endpoints: https://dashboard.pftoligarchy.com/upgrades; https://dashboard.pftoligarchy.com/api/upgrades
- Upstream dependencies: PFT Reputation Scoring API; Observed validator version metadata
- Known downstream consumers: Operators following software rollouts
- Portability: `portable` - Version adoption tracking is generic once version metadata is available.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /upgrades and compare the UI against /api/upgrades.
- Beginner task: Add a clearer explanation for what counts as the latest observed version in the rollout summary.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Blast Radius Detector
- `artifact_id`: `blast-radius-detector`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/blast-radius
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public detector for correlated infrastructure concentration and dependency-failure impact across validators.
- Inputs: Validator dependency metadata; Provider and network concentration data
- Outputs: HTML dashboard; JSON blast-radius report
- APIs/endpoints: https://dashboard.pftoligarchy.com/blast-radius; https://dashboard.pftoligarchy.com/api/blast-radius
- Upstream dependencies: PFT Reputation Scoring API; Concentration and dependency analysis logic
- Known downstream consumers: Operators assessing correlated-failure risk
- Portability: `portable` - The detector logic is reusable anywhere validator dependency metadata can be collected.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /blast-radius and compare it with /api/blast-radius.
- Beginner task: Add one explanatory tooltip that helps a new contributor understand what a high-impact dependency means.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Dataset Schema and Browser
- `artifact_id`: `dataset-schema-browser`
- Type: `dataset_api`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/dataset
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public dataset browser and schema surface for daily snapshots, diffs, timeseries, and exports from the scoring pipeline.
- Inputs: Stored scoring rounds; Topology and incident history; Snapshot generation logic
- Outputs: HTML browser; JSON schema; JSON snapshots; CSV and ZIP export paths
- APIs/endpoints: https://dashboard.pftoligarchy.com/dataset; https://dashboard.pftoligarchy.com/api/dataset/schema; GET /api/dataset/latest; GET /api/dataset/export
- Upstream dependencies: PFT Reputation Scoring API; Dataset snapshot generation
- Known downstream consumers: Researchers reusing validator data; Builders who need machine-readable snapshots
- Portability: `portable` - Versioned snapshot publishing is useful for any network scoring pipeline with historical data.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /dataset and fetch /api/dataset/schema or /api/dataset/latest.
- Beginner task: Write a tiny script that fetches the dataset schema and prints the top-level object names.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`

### Integrity Dashboard
- `artifact_id`: `integrity-dashboard`
- Type: `dashboard`
- Status: `active`
- Public URL: https://dashboard.pftoligarchy.com/integrity
- Repo URL: https://github.com/johanstrubs/pft-reputation-scoring
- Maintainer: johanstrubs
- License: unknown
- Verification level: `endpoint_sampled`
- Last verified: `2026-05-01`
- Summary: Public integrity and provenance surface for source freshness, coverage, collector history, and recent scoring hashes.
- Inputs: Collector run history; Per-source health data; Coverage metrics; Round content hashes
- Outputs: HTML dashboard; JSON integrity report
- APIs/endpoints: https://dashboard.pftoligarchy.com/integrity; https://dashboard.pftoligarchy.com/api/integrity; POST /api/integrity/test-stale-source
- Upstream dependencies: PFT Reputation Scoring API; Collector source-health recording; Stored round hashes
- Known downstream consumers: Operators validating score freshness and provenance
- Portability: `portable` - Integrity and provenance reporting is broadly reusable on any public scoring or telemetry dashboard.
- Local reproduction path: Run the pft-reputation-scoring app locally.; Open /integrity and compare it with /api/integrity.; Optionally exercise the synthetic stale-source path in a controlled local environment.
- Beginner task: Add one small note explaining how a stale source affects downstream scores on the integrity page.
- Contributor entry points: `can_reproduce=yes`, `can_extend=yes`, `can_integrate=yes`, `can_fork=yes`
