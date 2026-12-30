#!/bin/sh
# rd.sh ar/it foundation 003 [004 ...] : a lesson as the coordinator reads it (one lesson a call: a longer print is cut)
cd "$(dirname "$0")/../../.." || exit 1
d=work/$1/$2; shift 2
for n in "$@"; do sed -n '/^== /,$p' "$d/$n.txt" | grep -v '^numeral\|^$'; echo; done
