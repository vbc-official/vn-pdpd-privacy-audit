#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

usage() {
  cat <<'EOF'
Vietnam PDPD Privacy Audit Runner (Luat 91/2025/QH15 & ND 356/2025/ND-CP)

Usage:
  ./scripts/run_pdpd_audit.sh [mode] [target] [extra-args...]

Modes:
  audit     Run Python PDPD auditor (default)
  dpia      Run TypeScript DPIA & cross-border generator
  consent   Run Node.js consent & cookie scanner
  --help    Show this help message
EOF
}

if [[ $# -eq 0 ]] || [[ "${1:-}" == "--help" ]] || [[ "${1:-}" == "-h" ]]; then
  usage
  exit 0
fi

MODE="$1"
shift || true

case "${MODE}" in
  audit)
    TARGET="${1:-${ROOT_DIR}/templates/sample-app-config.json}"
    shift || true
    exec python3 "${SCRIPT_DIR}/pdpd_audit.py" "${TARGET}" "$@"
    ;;
  dpia)
    exec node "${SCRIPT_DIR}/dpia_generator.ts" "$@"
    ;;
  consent)
    TARGET="${1:-${ROOT_DIR}/templates/privacy-policy-nd30.html}"
    shift || true
    exec node "${SCRIPT_DIR}/consent_scanner.js" "${TARGET}" "$@"
    ;;
  *)
    exec python3 "${SCRIPT_DIR}/pdpd_audit.py" "${MODE}" "$@"
    ;;
esac
