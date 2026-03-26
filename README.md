# Integration Contract Evidence Collector

A CLI tool that collects and packages evidence proving that an agent-tool integration is correct and safe in a specific deployment context. It normalizes outputs from various testing artifacts into a single, reusable, auditable JSON "Evidence Bundle".

## Purpose

The farm has many contract/testing artifacts (gap validators, contract samplers, safe data contracts, sandbox replayers, diffing/replay tools, threat-model findings, ledger entries, latency profiling). This tool unifies their outputs into a single bundle that other agents and CI steps can consume to make go/no-go decisions.

## Installation

No installation required. Requires Python 3.7+.

## Usage

```bash
python3 main.py -i <integration_id> -r <run_id> -o <output_file> [options]
```

### Required Arguments

- `-i, --integration`: Integration identifier (agent/toolchain name)
- `-r, --run-id`: Run identifier or trace locator
- `-o, --output`: Output file path for evidence bundle

### Optional Evidence Sources

- `--smoke-report PATH`: Smoke test report JSON (from smoke-run harness)
- `--gap-report PATH`: Gap validator report JSON
- `--lint-report PATH`: Contract linter report JSON (from tool call contract linter)
- `--replay-report PATH`: Sandbox replay/diff report JSON
- `--ledger PATH`: Tool call ledger JSON (historical execution data)

### Other Options

- `--commit SHA`: Commit SHA for traceability

## Examples

### Basic usage with smoke test and lint report:
```bash
python3 main.py \
  -i search_agent_v1 \
  -r run_20240326_001 \
  --smoke-report reports/smoke_latest.json \
  --lint-report reports/contract_lint.json \
  --commit abc123def456 \
  -o evidence_bundle.json
```

### Full evidence collection:
```bash
python3 main.py \
  -i payment_processor_integration \
  -r ci_build_789 \
  --smoke-report smoke_report.json \
  --gap-report gap_analysis.json \
  --lint-report lint_results.json \
  --replay-report replay_diff.json \
  --ledger tool_ledger.json \
  --commit $(git rev-parse HEAD) \
  -o full_evidence_bundle.json
```

## Output Format

The evidence bundle is a JSON file with:

```json
{
  "metadata": {
    "integration_id": "string",
    "run_id": "string",
    "collected_at": "ISO 8601 timestamp",
    "commit_sha": "string or null"
  },
  "evidence": {
    "smoke_test": { ... },      // from smoke-run harness
    "gap_validation": { ... },  // from gap validator
    "contract_lint": { ... },   // from contract linter
    "replay": { ... },          // from sandbox replayer
    "ledger": { ... }           // from tool call ledger
  }
}
```

Each evidence type contains the original output from the respective tool. Missing sources are simply omitted from the `evidence` object.

## Error Handling

- Invalid JSON files are skipped with a warning (stderr)
- Output file write errors produce exit code 2
- All other errors produce exit code 1

## Exit Codes

- `0`: Success
- `1`: General error (missing required args, etc.)
- `2`: Output write error

## Integration with CI/CD

This tool can be used in CI pipelines to create evidence artifacts that downstream stages can consume:

```yaml
- name: Collect integration evidence
  run: |
    python3 main.py \
      -i ${{ matrix.integration }} \
      -r ${{ github.run_id }} \
      --smoke-report smoke.json \
      --gap-report gap.json \
      --lint-report lint.json \
      --commit ${{ github.sha }} \
      -o evidence/${{ matrix.integration }}.json
```

The resulting bundle can be archived as an artifact, uploaded to a dashboard, or used by subsequent validation steps.
