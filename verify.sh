#!/bin/bash
# Quick verification test for the Evidence Collector

set -e

echo "=== Testing Integration Contract Evidence Collector ==="
echo ""

# Create test data
cat > /tmp/smoke_test.json << 'EOF'
{
  "profile": "test",
  "timestamp": 1234567890.0,
  "tests": {"tool_availability": [{"tool": "test_tool", "available": true}]},
  "overall": "pass"
}
EOF

cat > /tmp/lint_test.json << 'EOF'
{"valid": true, "tool_name": "test", "violations": []}
EOF

# Run the collector
echo "Running: python3 main.py -i test_integration -r test_run --smoke-report /tmp/smoke_test.json --lint-report /tmp/lint_test.json -o /tmp/evidence.json"
python3 main.py -i test_integration -r test_run --smoke-report /tmp/smoke_test.json --lint-report /tmp/lint_test.json -o /tmp/evidence.json

# Verify output
echo ""
echo "Checking output..."
if [ ! -f /tmp/evidence.json ]; then
    echo "✗ Output file not created"
    exit 1
fi

if python3 -m json.tool /tmp/evidence.json > /dev/null 2>&1; then
    echo "✓ Valid JSON output"
else
    echo "✗ Invalid JSON"
    exit 1
fi

if grep -q '"integration_id": "test_integration"' /tmp/evidence.json; then
    echo "✓ Metadata correctly populated"
else
    echo "✗ Metadata missing or incorrect"
    exit 1
fi

if grep -q '"smoke_test"' /tmp/evidence.json && grep -q '"contract_lint"' /tmp/evidence.json; then
    echo "✓ Evidence sources collected"
else
    echo "✗ Evidence sources missing"
    exit 1
fi

echo ""
echo "=== All tests passed ==="
rm -f /tmp/smoke_test.json /tmp/lint_test.json /tmp/evidence.json
