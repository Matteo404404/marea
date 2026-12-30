#!/bin/sh
# Coordinator's view of one finished week: week.sh NAME STAGE N (e.g. ru-it foundation 3)
cd "$(dirname "$0")/../../.." || exit 1
F=work/tools/addbase/state-$1-$2.json
python3 -I -c "import json;s=json.load(open('$F'));[print(k,v.get('status'),v.get('lessons'),v.get('commit','')[:60]) for k,v in s.items()]"
C=$(python3 -I -c "import json;print(json.load(open('$F')).get('$3',{}).get('commit','').split(' ')[0])")
[ -n "$C" ] || exit 0
L=$(git show --name-only --format= "$C" | grep "/$2/[0-9]")
for f in $L; do target/release/marea --check "$f" | grep -v 'ok, 1 lessons'; done
case $1 in ru-*)
  echo "== stress: wrong, then unknown to the dictionary, then where the Silero model disagrees"
  python3 -I work/tools/stress_ru.py $L
  python3 -I work/tools/stress_ru.py --unknown $L
  "$HOME/.local/share/marea-stress/venv/bin/python" -I work/tools/stress_ru.py --context $L 2>/dev/null | grep -vE '(-нибудь|-таки|-то|-ка) \|' ;;
de-*)
  LT=${LT:-$HOME/.local/share/marea-german/LanguageTool-6.6}
  echo "== German: wrong, then doubtful, then words with no figure, then LanguageTool (word order and the case a verb wants: read them)"
  python3 -I work/tools/check_de.py $L
  python3 -I work/tools/check_de.py --unknown $L
  python3 -I work/tools/figure_de.py $L | grep -E ": lesson [0-9]+: |: built: "
  W=$(python3 -I -c "import json;print(json.load(open('$F'))['$3']['lessons'])")
  python3 -I work/tools/lt_check.py "$LT" de it "$2:$W" ;;
zh-*)
  LT=${LT:-$HOME/.local/share/marea-german/LanguageTool-6.6}
  echo "== Chinese: wrong, then not as in the plan, then doubtful, then the words above the level (HSK=5 week.sh ...), then LanguageTool"
  python3 -I work/tools/check_zh.py $L
  python3 -I work/tools/plan_zh.py "work/zh/it/$2.md" $L
  python3 -I work/tools/check_zh.py --unknown $L
  python3 -I work/tools/check_zh.py --hsk "${HSK:-3}" $L
  W=$(python3 -I -c "import json;print(json.load(open('$F'))['$3']['lessons'])")
  python3 -I work/tools/lt_check.py "$LT" zh it "$2:$W" ;;
ar-*)
  LT=${LT:-$HOME/.local/share/marea-german/LanguageTool-6.6}
  echo "== Arabic: wrong, then not as in the plan, then doubtful, then the transliteration, then the words above the level (LEVEL=B1 week.sh ...), then LanguageTool"
  python3 -I work/tools/check_ar.py $L
  python3 -I work/tools/plan_ar.py "work/ar/it/$2.md" $L
  python3 -I work/tools/check_ar.py --unknown $L
  python3 -I work/tools/translit_ar.py --all $L
  python3 -I work/tools/check_ar.py --level "${LEVEL:-A2}" $L
  W=$(python3 -I -c "import json;print(json.load(open('$F'))['$3']['lessons'])")
  python3 -I work/tools/lt_check.py "$LT" ar it "$2:$W" ;;
esac
echo "== review tail"; tail -c 2000 "work/tools/logs/$1-$2-w$3-review.log"
