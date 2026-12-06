#!/bin/sh
# exits when the stage's state file shows a new finished week, a failure, or the runner stops
F="work/tools/addbase/state-$1.json"; seen=$(grep -c '"done"' "$F" 2>/dev/null || echo 0)
while sleep 30; do
  n=$(grep -c '"done"' "$F" 2>/dev/null || echo 0)
  [ "$n" != "$seen" ] && { echo "week done ($n)"; exit 0; }
  grep -q 'gatefail\|"error"' "$F" 2>/dev/null && { echo failed; exit 0; }
  pgrep -f "addbase/run.py . work/tools/addbase/$2" >/dev/null || { echo "runner stopped"; exit 0; }
done
