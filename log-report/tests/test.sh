#!/bin/bash
# Ensure the logs directory exists
mkdir -p /logs/verifier

# Run pytest producing the CTRF JSON report in the expected location
set +e
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
exit_code=$?
set -e

# Write reward based on the test status
if [ $exit_code -eq 0 ]; then
  echo "1" > /logs/verifier/reward.txt
else
  echo "0" > /logs/verifier/reward.txt
fi

exit $exit_code
