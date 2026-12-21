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
esac
echo "== review tail"; tail -c 2000 "work/tools/logs/$1-$2-w$3-review.log"
