"""How many of a language's most frequent words a course's Foundation dialogues use, and
the most frequent ones missing (a frequency list from subtitles: work/freq/<lang>.txt).
usage: python3 -I vocab_cover.py <repo> <lang> [top] [missing to show]"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from words import unmet_arabic  # noqa: E402

repo, lang = Path(sys.argv[1]), sys.argv[2]
top = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
show = int(sys.argv[4]) if len(sys.argv) > 4 else 80
WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", re.UNICODE)
text = "".join(p.read_text() for p in sorted((repo / "content" / lang).glob("foundation-*.txt")))
seen = {w.lower().replace("’", "'") for l in text.split("\n") if l.startswith("- ") for w in WORD.findall(l[2:])}
freq = [l.split()[0] for l in (repo / "work" / "freq" / f"{lang}.txt").read_text().split("\n") if l.strip()]
freq = [w for w in freq if WORD.fullmatch(w)][:top]
missing = unmet_arabic(freq, text) if lang == "ar" else [w for w in freq if w not in (text if lang == "zh" else seen)]  # Chinese lines have no spaces
print(f"{lang}: {top - len(missing)}/{top} of the most frequent words ({100 - 100 * len(missing) // top}%); missing: {' '.join(missing[:show])}")
