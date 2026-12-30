"""Writes work/freq/<lang>-missing.txt: the most frequent words of the language (subtitle
frequencies) that no Foundation dialogue uses yet, for writers to bring in.
usage: python3 -I vocab_missing.py <repo> <lang> [top]"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
repo, lang = Path(sys.argv[1]), sys.argv[2]
top = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
import re  # noqa: E402

from words import unmet_arabic  # noqa: E402

WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", re.UNICODE)
text = "".join(p.read_text() for p in sorted((repo / "content" / lang).glob("foundation-*.txt")))
seen = {w.lower().replace("’", "'") for l in text.split("\n") if l.startswith("- ") for w in WORD.findall(l[2:])}
freq = [l.split()[0] for l in (repo / "work" / "freq" / f"{lang}.txt").read_text().split("\n") if l.strip()]
missing = [w for w in freq if WORD.fullmatch(w) and len(w) > 1][:top]
missing = unmet_arabic(missing, text) if lang == "ar" else [w for w in missing if w not in (text if lang == "zh" else seen)]  # Chinese lines have no spaces
out = repo / "work" / "freq" / f"{lang}-missing.txt"
out.write_text("\n".join(missing) + "\n")
print(f"{out}: {len(missing)} of the {top} most frequent words not yet in any Foundation dialogue")
