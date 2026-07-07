#!/bin/bash

mkdir -p /logs/verifier
pytest /tests/test_outputs.py -rA --ctrf=/logs/verifier/ctrf.json
EXIT_CODE=$?

if [ $EXIT_CODE -eq 0 ]; then
  echo 1 > /app/reward.txt
else
  echo 0 > /app/reward.txt
fi
