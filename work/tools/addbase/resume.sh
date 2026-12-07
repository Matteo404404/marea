#!/bin/sh
# Started by a timer: resumes one stage of a base addition (used when the run is paused to wait for fresh usage).
cd "$(dirname "$0")/../../.." || exit 1
exec python3 -I work/tools/addbase/run.py . "work/tools/addbase/$1.json" "$2" >> "work/tools/logs/$1-$2-runner.log" 2>&1
