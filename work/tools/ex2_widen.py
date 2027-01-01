"""Proposes wider blanks for exercise 2: the word that was missing plus the phrase around it, as many words as the books leave out.
usage: python3 -I work/tools/ex2_widen.py LANG STAGE > EDITS     (from the repository; then a reader corrects it and ex2_edits.py applies it)
Each sentence comes out as "1 El [vecino ha visto] un gato", with its translation after " | " for the reader.
# shortcut: it knows phrases only from little words and punctuation (and the book's word list), so every line must still be read."""
import glob, re, sys, unicodedata

# words that cannot end what is missing, nor stand alone just before it: they hang on the next word
OPEN = {k: set(v.split()) for k, v in {
    "en": "a an the of to in on at for with from by into about as than my your his her its our their this that these those and or but nor not no very so too more most is are was were am be been have has had do does did will would can could should must may might i you he she we they it's i'm don't doesn't didn't won't can't isn't if when while because who which whose every each some any",
    "fr": "un une le la les l' de du des d' à au aux en dans sur sous pour avec sans par chez vers mon ma mes ton ta tes son sa ses notre votre leur nos vos leurs ce cet cette ces et ou mais ni ne très plus moins trop si je tu il elle on nous vous ils elles me te se y j'ai est a sont ont suis es as avons avez que qui dont où quand comme chaque quelques tout toute tous toutes il",
    "nl": "een de het 't van in op aan bij met voor naar uit om te tot door over onder zonder mijn jouw je zijn haar ons onze jullie hun uw dit dat deze die en of maar niet geen heel erg zo te ik jij hij zij ze wij we u is ben bent was waren heb hebt heeft hebben had als toen omdat dat wie elke iedere er",
    "pt": "um uma o a os as de do da dos das d' em no na nos nas a ao à aos às por pelo pela pelos pelas para com sem sobre entre até o meu a minha meu minha meus minhas teu tua seu sua seus suas nosso nossa este esta estes estas esse essa esses essas aquele aquela e ou mas nem não muito mais menos tão que se eu tu ele ela nós eles elas é são está estão foi era tem há me te se lhe cada quando como porque",
    "de": "ein eine einen einem einer eines kein keine keinen keinem der die das den dem des von vom in im ins an am ans auf bei beim mit für nach zu zum zur aus um über unter vor hinter neben zwischen durch ohne gegen seit bis mein meine meinen meinem meiner dein deine deinen sein seine seinen seinem seiner ihr ihre ihren ihrem ihrer unser unsere euer eure dieser diese dieses diesen diesem jeder jede jedes jeden und oder aber denn nicht sehr so zu ganz ich du er sie es wir man ist sind war waren hat haben hatte wird werden als wenn weil dass ob wie",
    "ru": "в во на к ко с со у о об обо от до из изо за под подо над по при про без для через между и или но а не ни очень так самый я ты он она мы вы они мой моя моё мои моего моей твой твоя наш наша ваш ваша его её их этот эта это эти этого этой тот та те что как когда если чтобы который которая каждый каждое каждую",
    "vi": "một hai ba những các mỗi của ở tại trong trên dưới với cho từ đến về bằng và hay hoặc nhưng mà không chưa đừng rất quá đã đang sẽ vẫn cũng còn lại là thì tôi anh chị em ông bà cháu nó họ chúng mình con cái chiếc quyển cuốn người khi nếu vì để rằng được bị do",
    "ar": "في من إلى على عن مع ب ل ك و ف أو ثم لا لم لن ما هل قد سوف كان كانت هذا هذه ذلك تلك كل بعض غير أن إن أنا أنت هو هي نحن هم يا الذي التي عند بعد قبل بين حتى لأن إذا كي دون بدون منذ تحت فوق أمام وراء حول",
}.items()}
OPEN["ar"] |= {"و" + w for w in OPEN["ar"]} | {"ف" + w for w in OPEN["ar"]}
LINK = {k: set(v.split()) for k, v in {  # words that open a new group: a good place to begin or to stop
    "en": "and or but because if when while who which that with without for in on at from to until before after as than",
    "fr": "et ou mais parce si quand pendant qui que dont où avec sans pour dans sur à au aux en de chez jusqu'à avant après comme",
    "nl": "en of maar omdat als toen terwijl die dat met zonder voor in op aan naar om tot na bij uit van",
    "pt": "e ou mas porque se quando enquanto que com sem para em no na nos nas a ao à de do da até antes depois como",
    "de": "und oder aber weil wenn als während der die das mit ohne für in im auf an am nach um bis vor zu zum zur bei aus von",
    "ru": "и или но а потому если когда пока который которая что чтобы с со без для в во на к ко до после как у из от",
    "vi": "và hay hoặc nhưng vì nếu khi mà với cho ở để từ đến như rồi thì",
    "ar": "و في من إلى على عن مع ثم لأن إذا الذي التي أن حتى قبل بعد عند بدون",
}.items()}


def bare(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t) if c not in "\u0301" and not "\u064b" <= c <= "\u0670") if re.search("[\u0400-\u0652]", t) else t
    return unicodedata.normalize("NFC", t).strip(" .,;:!?¿¡«»“”\"()—–…؟،؛").replace("’", "'").lower()


def aim(stage, n, lang):
    lo, hi = {"perfectionnement": (5, 8), "mastery": (6, 10)}.get(stage) or ((2, 3) if n <= 20 else (3, 4) if n <= 60 else (4, 6))
    return (round(lo * 1.3), round(hi * 1.4)) if lang == "vi" else (lo, hi)


def widen(s, lang, lo, hi, pairs):
    toks, key, inside = [], set(), False
    for raw in s.split():
        if "[" in raw or inside:
            key.add(len(toks))
        inside = raw.rfind("[") > raw.rfind("]") or (inside and "]" not in raw)
        toks.append(re.sub(r"[\[\]]", "", raw))
    word = [bool(re.search(r"\w", t)) for t in toks]
    low = [bare(t) for t in toks]
    spans, run = [], []
    for i in sorted(key):
        if run and i != run[-1] + 1:
            spans.append(run); run = []
        run.append(i)
    spans.append(run)
    size = lambda i, j: sum(word[i:j])

    def edge(i):
        if i in (0, len(toks)):
            return 3
        a, b = low[i - 1], low[i]
        if not word[i] or not word[i - 1]:
            return 1.5
        if re.search(r"[,;:.!?»”،؛؟]$", toks[i - 1]):
            return 3
        if a + " " + b in pairs:
            return -4
        return (-3 if a in OPEN[lang] or a.endswith("'") else 0) + (1.5 if b in LINK[lang] else 0)

    def best(need):
        top = None
        for i in range(0, need[0] + 1):
            for j in range(need[-1] + 1, len(toks) + 1):
                if not word[i] or not word[j - 1]:
                    continue
                k = size(i, j); mid = toks[i:j - 1]
                sc = edge(i) + edge(j) + 0.7 * min(k, hi) - 3 * max(0, k - hi) - 2 * max(0, min(lo, size(0, len(toks))) - k)
                sc -= 0.8 * sum(bool(re.search(r"[,;:—]$", t)) for t in mid) + 4 * sum(bool(re.search(r"[.!?؟…]$", t)) for t in mid)
                text = " ".join(toks[i:j]); sc -= 4 * any(text.count(a) != text.count(b) for a, b in ("«»", "“”", "()")) + 4 * (text.count('"') % 2)
                if top is None or sc > top[0]:
                    top = (sc, i, j)
        return top[1:]
    whole = spans[0] + spans[-1]
    out = [best([whole[0], whole[-1]])] if size(min(whole), max(whole) + 1) <= hi + 1 else [best(x) for x in (spans[0], spans[-1])]
    if len(out) == 2 and out[0][1] >= out[1][0]:
        out = [(out[0][0], out[1][1])] if size(out[0][0], out[1][1]) <= hi + 3 else [(spans[0][0], spans[0][-1] + 1), out[1]] if spans[0][-1] + 1 < out[1][0] else [out[1]]
    for i, j in out:
        a = len(toks[i]) - len(re.sub(r"^\W+", "", toks[i])); toks[i] = toks[i][:a] + "[" + toks[i][a:]
        z = re.search(r"[^\w\u0301\u064b-\u0670]*$", toks[j - 1])[0]; toks[j - 1] = toks[j - 1][:len(toks[j - 1]) - len(z)] + "]" + z
    return " ".join(toks)


def main():
    lang, stage = sys.argv[1:3]
    pairs = set()
    for f in glob.glob(f"content/{lang}/appendix-*.txt"):
        for line in open(f, encoding="utf-8"):
            if re.search(r"\| [\d ]+$", line):  # the book's words and phrases
                w = [bare(x) for x in re.sub(r"\(.*?\)", "", line.split(" | ")[0]).split()]
                pairs |= {a + " " + b for a, b in zip(w, w[1:])}
    for f in sorted(glob.glob(f"content/{lang}/{stage}-*.txt")):
        for b in re.split(r"(?m)^(?=== \d)", open(f, encoding="utf-8").read())[1:]:
            x = re.search(r"(?m)^ex2:[ \t]*\n((?:(?:- |  ).*\n?)+)", b)
            if not x:
                continue
            n = int(b.split()[1]); print(f"== {n}")
            for i, item in enumerate(re.findall(r"- .*\n(?:  .*\n?)*", x[1]), 1):
                s, *rest = item.rstrip("\n").split("\n")
                tr = " | ".join(re.sub(r"^\s+", "", r) for r in rest if not r.startswith("  pron"))
                print(f"{i} {widen(s[2:], lang, *aim(stage, n, lang), pairs)} | {tr}")


if __name__ == "__main__":
    assert widen("Il [y] a des œufs ce soir.", "fr", 2, 3, set()).startswith("[Il y a]")
    assert widen("Wir [müssen] heute Brot [kaufen].", "de", 3, 5, set()) == "[Wir müssen heute Brot kaufen]."
    main()
