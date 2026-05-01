# Post Fiat Artifact Reuse Registry

This repository is a public discovery and reuse map for shipped Post Fiat artifacts. It is meant to help contributors, operators, and builders quickly answer a few practical questions:

- What already exists?
- Where does it live?
- What does it expose?
- How can I test it locally?
- Is it something I can extend, integrate, or fork?

This is not an audit or certification system. Unknown values are left as `unknown` instead of inferred.

## Files

- `artifacts.json` - Structured source of truth for every registry entry
- `CATALOG.md` - Human-readable catalog grouped by category
- `artifacts.csv` - Flat export for filtering or downstream scripts
- `scripts/generate_outputs.py` - Regenerates `CATALOG.md` and `artifacts.csv` from `artifacts.json`

## Inclusion Rules

An artifact qualifies if it is public or publicly discoverable and is at least one of:

- A public repository
- A public API or dataset endpoint
- A public dashboard or web tool
- A CLI or operator utility
- A reusable reference implementation or service component

The registry currently spans three categories:

- `official_project_artifact`
- `community_operator_tool`
- `community_infrastructure_service`

## Field Definitions

Each artifact entry includes these required fields:

- `artifact_id`: Stable machine-friendly identifier
- `name`: Human-readable artifact name
- `category`: One of the three registry categories
- `artifact_type`: Repository, API, CLI, dashboard, dataset API, or similar surface type
- `short_description`: One-sentence summary of what the artifact does
- `public_url`: Primary public URL for discovery or use
- `repo_url`: Source repository if applicable
- `status`: `active`, `experimental`, `archived`, or `unknown`
- `maintainer`: Public maintainer name if known
- `license`: Declared license if known, otherwise `unknown`
- `network_specificity`: `postfiat-only`, `xrpl-derived`, or `portable`
- `source_of_truth`: URLs or local docs used to populate the entry
- `last_verified_at`: Date the entry was last reviewed
- `verification_level`: Highest verification tier assigned to the entry

Additional reuse fields cover:

- Inputs consumed
- Outputs or formats produced
- Exposed APIs or endpoints
- Upstream dependencies
- Known downstream consumers
- Portability assessment and rationale
- Local reproduction or test path
- Beginner task suggestion
- Contributor entry-point tags

## Verification Levels

- `repo_verified`: Public repository or primary code URL was checked
- `url_verified`: Primary public URL was checked
- `endpoint_sampled`: At least one live endpoint was sampled with a successful GET request
- `run_path_documented`: A concrete local run or test path was documented from the repo or artifact docs

Entries may contain extra verification details such as sampled endpoint URL, HTTP status, and notes.

## Regeneration

Regenerate the derived files from `artifacts.json`:

```bash
python3 scripts/generate_outputs.py
```

## Contribution / Update Process

1. Add or update the artifact entry in `artifacts.json`.
2. Keep unknown values explicit rather than guessing.
3. Re-run `python3 scripts/generate_outputs.py`.
4. Link-check the primary URL and sample a live endpoint when the artifact exposes one and sampling is safe.
5. Update `last_verified_at`, `verification_level`, and any verification notes you changed.

## Known Limitations

- Some artifacts share a common repository but are still listed separately because they are distinct public surfaces with their own URLs and reuse value.
- Stateful POST flows were documented but not blindly exercised where doing so would create live subscriptions or side effects.
- Licenses are only recorded when they were visible in the repo or artifact docs during verification.
