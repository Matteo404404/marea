#!/bin/sh
# chk_ar.sh foundation 3 7 : every check on corrected Arabic lessons; prints only what is not as it should be
cd "$(dirname "$0")/../../.." || exit 1
export LC_ALL=C.UTF-8
D=work/ar/it/$1; L=$(seq -f "$D/%03g.txt" "$2" "$3")
python3 -I work/tools/translit_ar.py $L --write | grep -v ": 0 lines"
for f in $L; do target/release/marea --check "$f" 2>&1 | grep -v "ok, 1 lessons" | sed "s|^|$f |"; done
python3 -I work/tools/check_ar.py $L
python3 -I work/tools/plan_ar.py "work/ar/it/$1.md" $L | grep -v "words (aim\|new words\|words in .* lessons"
python3 -I work/tools/check_ar.py --unknown $L | grep -v "a rare reading\|a name here\|a fragment"
[ "$1" = foundation ] && python3 -I work/tools/progression.py . ar/it "$1" 1 "$3" | grep -B1 "not met" | head -20
python3 -I work/tools/lengthen_check.py "$D" "$D" "$2" "$3" | grep -v " ok"
python3 -I work/tools/extra_checks.py "$D"/*.txt | tail -20
python3 work/tools/voices.py "$D" --check | tail -3
python3 -I work/tools/table_zh.py "$D" "$3" "$3"
