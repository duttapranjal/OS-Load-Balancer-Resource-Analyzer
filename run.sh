#!/bin/bash

# OS Load Balancer & Resource Analyzer
# Main Bash Launcher

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "============================================================"
echo "      OS LOAD BALANCER & RESOURCE ANALYZER"
echo "============================================================"
echo
echo "Starting application..."
echo

python3 "$PROJECT_DIR/main.py"

EXIT_CODE=$?

echo
echo "============================================================"

if [ $EXIT_CODE -eq 0 ]; then
    echo "Application finished successfully."
else
    echo "Application exited with code: $EXIT_CODE"
fi

echo "============================================================"

exit $EXIT_CODE
