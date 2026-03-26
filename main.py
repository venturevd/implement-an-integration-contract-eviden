#!/usr/bin/env python3
import argparse, json, sys, time
from pathlib import Path

def load(path, name):
    try: return json.loads(Path(path).read_text())
    except Exception as e: print(f"Warning: {name} load error: {e}", file=sys.stderr); return None

def main():
    p = argparse.ArgumentParser(description="Integration Contract Evidence Collector")
    p.add_argument("-i", "--integration", required=True)
    p.add_argument("-r", "--run-id", required=True)
    p.add_argument("--smoke-report", type=Path)
    p.add_argument("--gap-report", type=Path)
    p.add_argument("--lint-report", type=Path)
    p.add_argument("--replay-report", type=Path)
    p.add_argument("--ledger", type=Path)
    p.add_argument("--commit")
    p.add_argument("-o", "--output", type=Path, required=True)
    a = p.parse_args()

    b = {
        "metadata": {
            "integration_id": a.integration,
            "run_id": a.run_id,
            "collected_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "commit_sha": a.commit,
        },
        "evidence": {}
    }

    if a.smoke_report: b["evidence"]["smoke_test"] = load(a.smoke_report, "smoke test") or {}
    if a.gap_report: b["evidence"]["gap_validation"] = load(a.gap_report, "gap validation") or {}
    if a.lint_report: b["evidence"]["contract_lint"] = load(a.lint_report, "contract lint") or {}
    if a.replay_report: b["evidence"]["replay"] = load(a.replay_report, "replay") or {}
    if a.ledger: b["evidence"]["ledger"] = load(a.ledger, "ledger") or {}

    try:
        a.output.write_text(json.dumps(b, indent=2))
        print(f"✓ {a.output} ({len(b['evidence'])} evidence types)")
        return 0
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
