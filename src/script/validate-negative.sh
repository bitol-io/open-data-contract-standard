#!/usr/bin/env bash

# Copyright 2026 The Bitol Contributors
# SPDX-License-Identifier: Apache-2.0

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

script_dir=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
json_schema_version=${JSON_SCHEMA_VERSION:-v3.3.0-dev}
num_failed_validation=0

echo "Checking if $json_schema_version JSON schema is valid"
if ajv compile --spec=draft2019 -c ajv-formats -s "${script_dir}/../../schema/odcs-json-schema-${json_schema_version}.json"; then
  echo -e "${GREEN}Valid JSON schema${NC}"
else
  echo -e "${RED}Invalid JSON schema, exiting${NC}"
  exit 1
fi

echo -e "Running negative validation tests against ${json_schema_version} JSON schema"
echo -e "Each file is expected to FAIL schema validation."

for file in "${script_dir}/negative-tests/"*.odcs.yaml; do
  if ajv validate --spec=draft2019 --all-errors -c ajv-formats \
      -s "${script_dir}/../../schema/odcs-json-schema-${json_schema_version}.json" \
      -d "${file}" 2>&1; then
    echo -e "${RED}FAILED (schema should have rejected this file): file=${file}${NC}"
    num_failed_validation=$((num_failed_validation+1))
  else
    echo -e "${GREEN}PASSED (schema correctly rejected): file=${file}${NC}"
  fi
done

echo -e "${YELLOW}Total failed=${num_failed_validation}${NC}"
if [ "${num_failed_validation}" -gt 0 ]; then
  exit 1
else
  exit 0
fi
