#!/bin/bash
# usage: splash_rounds.sh ROUND label hf_id model_dir draft_dir effort
R=$1; LABEL=$2; ID=$3; MDIR=$4; DDIR=$5; EFF=$6
SSH="ssh -o IdentitiesOnly=yes -i $HOME/.ssh/id_ed25519 USER@m5max.local"
$SSH 'P=$(pgrep -f server.server | head -1); [ -n "$P" ] && kill -INT $P; for i in $(seq 1 30); do lsof -tiTCP:8013 -sTCP:LISTEN >/dev/null || break; sleep 2; done'
ARGS="--model $ID --host 0.0.0.0 --port 8013 --max-context 65536 --language-only --no-webui"
[ -n "$MDIR" ] && ARGS="$ARGS --model-dir $MDIR"
[ -n "$DDIR" ] && ARGS="$ARGS --draft-model $DDIR"
[ -n "$EFF" ] && ARGS="$ARGS --default-reasoning-effort $EFF"
$SSH "cd ~/splash-cli && nohup python/bin/python3 -m install.launcher serve $ARGS > ~/splash-dl/serve-$LABEL-r$R.log 2>&1 < /dev/null &"
for i in $(seq 1 120); do curl -s -m 3 http://m5max.local:8013/v1/models | grep -q '"id"' && break; sleep 5; done
cd "$(dirname "$0")" && BENCH_SERIES=ext BENCH_URL=http://m5max.local:8013/v1 BENCH_MODEL_ID="$ID" BENCH_TA=7200 BENCH_TB=3600 python3 -u bench2.py $R splash/$LABEL
