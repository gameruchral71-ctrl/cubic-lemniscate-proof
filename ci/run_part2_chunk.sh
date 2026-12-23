#!/usr/bin/env bash
# Run one of the four Part 2 chunks (0-3) exactly as in logs/part2_chunk<k>.log.
# The chunk boundaries are the consecutive values in cuts.txt.
# Usage: ci/run_part2_chunk.sh <0|1|2|3>   (works from any directory; the log goes to the repository root)
set -euo pipefail
cd "$(dirname "$0")/.."
k="${1:-}"
case "$k" in
  [0-3]) ;;
  *) echo "usage: $0 <0|1|2|3>" >&2; exit 2 ;;
esac
read -r -a C < cuts.txt
lo="${C[$k]}"; hi="${C[$((k + 1))]}"
python3 part2_large_alpha.py 0.02 1.01 "$lo" "$hi" | tee "out_part2_chunk$k.log"
grep -q "^PART 2 DONE" "out_part2_chunk$k.log"
