#!/bin/bash
cd "$(dirname "$0")"
for R in 2 3; do
  BENCH_SERIES=ext BENCH_URL=http://m5max.local:47832/v1 BENCH_MODEL_ID=iq3_s BENCH_TA=720 BENCH_TB=720 python3 -u bench2.py $R strata/qwen3.8-flash-next-iq3_s
  python3 - $R <<'PY' || { echo "=== raus in Runde $R"; break; }
import json,sys
r=[json.loads(l) for l in open('results-ext.jsonl') if '"strata/' in l][-1]
sys.exit(0 if r.get('status')=='ok' and ((r.get('b') or {}).get('test') or {}).get('pct',0)>=80 else 1)
PY
done
echo STRATA DONE
