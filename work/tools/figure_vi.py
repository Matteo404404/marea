#!/usr/bin/env python3
"""Figured pronunciation for Spanish readers, from Vietnamese, by the key in
content/vi/pronunciation.md: one respelled word per syllable, then its tone
arrow, the sentence's punctuation after the arrow.

    figure_vi.py FILE...        rewrite every pron.es line from its dialogue
                                line and print what changed
    figure_vi.py --say TEXT     print the figure of TEXT
    figure_vi.py --base en FILE... [--write]
                                add numeral.pron.en and pron.en (after en:)
                                on exactly the items that have a pron.es,
                                each converted from it to the English signs
                                (es_to_en: same words, hand corrections kept);
                                existing pron.en lines are kept. Without
                                --write it prints what it would add.
    figure_vi.py --base en --say TEXT
                                the figure of TEXT for English readers
    figure_vi.py --test         self-check: es and English cases, and the
                                conversion against the direct English figure
                                on every distinct pron.es line in content/vi

Foreign names (any syllable this script cannot read as Vietnamese) are kept
lowercase with →, as the writer's brief says. The English signs follow the
section "For English speakers" of content/vi/pronunciation.md.
"""
import re, sys, unicodedata
from pathlib import Path

TONES = {'̀': '→', '́': '↑', '̉': '✓', '̃': '✓', '̣': '↓'}
ONSETS = [('ngh', 'ng'), ('ng', 'ng'), ('nh', 'ñ'), ('ch', 'ch'), ('tr', 'ch'),
          ('th', 'th'), ('kh', 'j'), ('ph', 'f'), ('gh', 'gu'), ('gi', 'z'),
          ('qu', 'cu'), ('d', 'z'), ('r', 'z'), ('đ', 'd'), ('x', 's'),
          ('s', 's'), ('b', 'b'), ('c', 'c'), ('k', 'c'), ('g', 'g'), ('h', 'h'),
          ('l', 'l'), ('m', 'm'), ('n', 'n'), ('t', 't'), ('v', 'v'), ('p', 'p')]
# Rimes, longest first: written rime -> figured rime (before the final consonant
# is attached). Order matters.
VOWELS = [('uyê', 'uiơ'), ('uya', 'uiơ'), ('iê', 'iơ'), ('yê', 'iơ'), ('ia', 'iơ'), ('ya', 'iơ'), ('uô', 'uơ'),
          ('ươ', 'ươ'), ('ưa', 'ươ'), ('ua', 'uơ'),
          ('ay', 'ăi'), ('au', 'ău'), ('ây', 'ơi'), ('âu', 'ơu'),
          ('oa', 'ua'), ('oă', 'uă'), ('oe', 'uè'), ('uy', 'ui'), ('uâ', 'uơ'),
          ('uê', 'ue'), ('uơ', 'uơ'),
          ('a', 'a'), ('ă', 'ă'), ('â', 'ơ'), ('e', 'è'), ('ê', 'e'), ('i', 'i'),
          ('y', 'i'), ('o', 'ò'), ('ô', 'o'), ('ơ', 'ơ'), ('u', 'u'), ('ư', 'ư')]
FINALS = ['ng', 'nh', 'ch', 'm', 'n', 'p', 't', 'c', 'i', 'y', 'o', 'u']
VI_LETTERS = set('aăâbcdđeêghiklmnoôơpqrstuưvxy')


def split_tone(syl):
    d = unicodedata.normalize('NFD', syl)
    arrow = '→'
    out = []
    for ch in d:
        if ch in TONES:
            arrow = TONES[ch]
        else:
            out.append(ch)
    return unicodedata.normalize('NFC', ''.join(out)), arrow


def figure_syllable(word):
    base, arrow = split_tone(word.lower())
    if not base or any(c not in VI_LETTERS for c in base):
        return None
    onset, rest = '', base
    for w, f in ONSETS:
        if base.startswith(w):
            # gi before a consonant or alone is g + i (gì, gìn)
            if w == 'gi' and (len(base) == 2 or base[2] not in 'aăâeêoôơuưy'):
                onset, rest = 'z', base[1:]
            # qu: the u is a glide, written as u in the figure
            elif w == 'qu':
                onset, rest = 'c', 'u' + base[2:]
            else:
                onset, rest = f, base[len(w):]
            break
    if onset == 'c' and rest[:1] in ('i', 'e', 'ê', 'y'):
        onset = 'qu'
    if onset == 'g' and rest[:1] in ('i', 'e', 'ê'):
        onset = 'gu'
    # qu + a: the glide u then a, not the diphthong ua
    glide = ''
    if base.startswith('qu') and len(rest) > 1:
        glide, rest = 'u', rest[1:]
    final = ''
    for f in FINALS:
        if rest.endswith(f) and len(rest) > len(f):
            final, rest = f, rest[:-len(f)]
            break
    nucleus = rest + (final if final in ('i', 'y', 'o', 'u') else '')
    tail = '' if final in ('i', 'y', 'o', 'u') else final
    fig = ''
    n = nucleus
    while n:
        for w, f in VOWELS:
            if n.startswith(w):
                fig += f
                n = n[len(w):]
                break
        else:
            return None
    # final glides: i/y as i, o/u as u (after the nucleus mapping above)
    if final in ('i', 'y', 'o', 'u') and len(nucleus) > 1:
        last = {'i': 'i', 'y': 'i', 'o': 'u', 'u': 'u'}[final]
        # the nucleus mapping turned the final into a vowel; replace its figure
        fig = fig[:-1] + last if not fig.endswith(('ăi', 'ău', 'ơi', 'ơu')) else fig
    if tail == 'nh':
        if fig.endswith('a'):
            fig, tail = fig + 'i', 'ñ'
        else:
            tail = 'ñ'
    elif tail == 'ch':
        if fig.endswith('a'):
            fig, tail = fig + 'i', 'c'
        else:
            tail = 'c'
    return onset + glide + fig + tail + arrow


def figure(text):
    out = []
    for tok in text.split():
        m = re.match(r'^([«"(¡¿]*)(.*?)([.,!?…:;»")]*)$', tok)
        _, word, post = m.groups()  # the pattern always matches
        if not word:
            continue
        f = figure_syllable(word)
        out.append((f if f else word.lower() + '→') + post)
    return ' '.join(out)


def rewrite(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    last = None
    changed = 0
    for i, line in enumerate(lines):
        m = re.match(r'^- (.*)$', line)
        if m:
            last = m.group(1)
        m = re.match(r'^(\s*)pron\.es: (.*)$', line)
        if m and last is not None:
            new = figure(last)
            if new != m.group(2):
                print(f'{path}:{i + 1}\n  {last}\n  - {m.group(2)}\n  + {new}')
                lines[i] = m.group(1) + 'pron.es: ' + new
                changed += 1
    open(path, 'w', encoding='utf-8').write('\n'.join(lines))
    return changed


def self_test():
    cases = {'chào': 'chau→', 'cô': 'co→', 'người': 'ngươi→', 'nước': 'nươc↑',
             'muốn': 'muơn↑', 'tiếng': 'tiơng↑', 'hoa': 'hua→', 'quá': 'cua↑',
             'xuân': 'suơn→', 'tay': 'tăi→', 'sau': 'său→', 'đâu': 'dơu→',
             'đây': 'dơi→', 'gì': 'zi→', 'giáo': 'zau↑', 'giường': 'zương→',
             'anh': 'aiñ→', 'sách': 'saic↑', 'minh': 'miñ→', 'thích': 'thic↑',
             'ghế': 'gue↑', 'kia': 'quiơ→', 'không': 'jong→', 'phở': 'fơ✓',
             'của': 'cuơ✓', 'nhỏ': 'ñò✓', 'máy': 'măi↑', 'việt': 'viơt↓',
             'có': 'cò↑', 'ngon': 'ngòn→', 'em': 'èm→', 'bảy': 'băi✓',
             'tôi': 'toi→', 'mời': 'mơi→', 'hai': 'hai→', 'mèo': 'mèu→',
             'trong': 'chòng→', 'nhanh': 'ñaiñ→', 'khỏe': 'juè✓', 'thủy': 'thui✓', 'chuyện': 'chuiơn↓'}
    bad = [(k, figure_syllable(k), v) for k, v in cases.items() if figure_syllable(k) != v]
    for k, got, want in bad:
        print(f'self-test: {k} -> {got}, want {want}')
    return not bad


# English readers (--base en), by the key's section "For English speakers".
# The same parse as figure_syllable, with the English signs: oo, ee, oh, O,
# eh, ay, eeơ, ooơ, w for the glide, ï and w for the final glides, ow for ao,
# k for c / k / q, χ for kh, tʰ for th, ñ for nh.
EN_ONSETS = [('ngh', 'ng'), ('ng', 'ng'), ('nh', 'ñ'), ('ch', 'ch'), ('tr', 'ch'),
             ('th', 'tʰ'), ('kh', 'χ'), ('ph', 'f'), ('gh', 'g'), ('gi', 'z'),
             ('qu', 'k'), ('d', 'z'), ('r', 'z'), ('đ', 'd'), ('x', 's'),
             ('s', 's'), ('b', 'b'), ('c', 'k'), ('k', 'k'), ('g', 'g'), ('h', 'h'),
             ('l', 'l'), ('m', 'm'), ('n', 'n'), ('t', 't'), ('v', 'v'), ('p', 'p')]
EN_NUCLEI = [('iê', 'eeơ'), ('yê', 'eeơ'), ('ia', 'eeơ'), ('ya', 'eeơ'), ('uô', 'ooơ'),
             ('ua', 'ooơ'), ('ươ', 'ươ'), ('ưa', 'ươ'), ('a', 'a'), ('ă', 'ă'), ('â', 'ơ'),
             ('e', 'eh'), ('ê', 'ay'), ('i', 'ee'), ('y', 'ee'), ('o', 'O'), ('ô', 'oh'),
             ('ơ', 'ơ'), ('u', 'oo'), ('ư', 'ư')]
# o / u before these vowels is the w glide (hoa, khỏe, thủy, xuân, thuế, thuở); qu always.
GLIDES = ('oa', 'oă', 'oe', 'uy', 'uâ', 'uê', 'uơ')
TOKEN = r'^([«"(¡¿]*)(.*?)([.,!?…:;»")]*)$'  # as in figure()
ARROWS = '→↑✓↓'


def onset_rest(base):
    """(written onset, English figure, rest) of a toneless syllable, as figure_syllable splits it."""
    for w, f in EN_ONSETS:
        if base.startswith(w):
            if w == 'gi' and (len(base) == 2 or base[2] not in 'aăâeêoôơuưy'):
                return w, f, base[1:]  # gì, gìn: z + i
            return w, f, base[len(w):]
    return '', '', base


def has_glide(syl):
    """True when the written syllable has the w glide."""
    w, _, rest = onset_rest(split_tone(syl.lower())[0])
    return (w == 'qu' and rest != '') or rest[:2] in GLIDES


def figure_syllable_en(word):
    base, arrow = split_tone(word.lower())
    if not base or any(c not in VI_LETTERS for c in base):
        return None
    w, onset, rest = onset_rest(base)
    glide = ''
    if w == 'qu' and rest:
        glide = 'w'
    elif rest[:2] in GLIDES:
        glide, rest = 'w', rest[1:]
    coda = ''
    for f in ('ng', 'nh', 'ch', 'm', 'n', 'p', 't', 'c', 'i', 'y', 'o', 'u'):
        if rest.endswith(f) and len(rest) > len(f):
            coda, rest = f, rest[:-len(f)]
            break
    nucleus, n = '', rest
    while n:
        for v, f in EN_NUCLEI:
            if n.startswith(v):
                nucleus, n = nucleus + f, n[len(v):]
                break
        else:
            return None
    if rest == 'a' and coda in ('y', 'u'):
        nucleus = 'ă'  # ay, au: the short a (ao keeps the long one)
    if coda in ('i', 'y'):
        tail = 'ï'
    elif coda in ('o', 'u'):
        nucleus, tail = (nucleus[:-1] + 'o', 'w') if nucleus.endswith('a') else (nucleus, 'w')
    elif coda in ('nh', 'ch'):
        tail = ('ï' if nucleus.endswith('a') else '') + ('ñ' if coda == 'nh' else 'k')
    else:
        tail = 'k' if coda == 'c' else coda
    return onset + glide + nucleus + tail + arrow


def figure_en(text):
    out = []
    for tok in text.split():
        _, word, post = re.match(TOKEN, tok).groups()
        if not word:
            continue
        f = figure_syllable_en(word)
        out.append((f if f else word.lower() + '→') + post)
    return ' '.join(out)


ES_ONSETS_EN = [('ng', 'ng'), ('ñ', 'ñ'), ('ch', 'ch'), ('th', 'tʰ'), ('j', 'χ'), ('f', 'f'),
                ('z', 'z'), ('d', 'd'), ('s', 's'), ('b', 'b'), ('c', 'k'), ('g', 'g'), ('h', 'h'),
                ('l', 'l'), ('m', 'm'), ('n', 'n'), ('t', 't'), ('v', 'v'), ('p', 'p')]
ES_VOWELS = 'aăèeiòoơuư'
ES_TO_EN = {'è': 'eh', 'e': 'ay', 'i': 'ee', 'ò': 'O', 'o': 'oh', 'u': 'oo', 'c': 'k'}


def es_word_to_en(word, syl):
    """One figured word in the Spanish signs -> the English signs. The written
    syllable settles what the Spanish signs merge: u before ơ or i is the w
    glide (tuần, thủy) or the vowel oo (muốn, vui)."""
    k = next((i for i, c in enumerate(word) if c in ARROWS), None)
    if k is None or (syl is not None and figure_syllable(syl) is None):
        return word  # a foreign name, kept as written
    core, rest = word[:k], word[k:]
    glide = has_glide(syl) if syl is not None else False
    out, i = [], 0
    if core[:2] in ('qu', 'gu') and core[2:3] in ('i', 'è', 'e'):
        out.append(core[0].replace('q', 'k'))  # kia, ghế: the u only spells the sound
        i = 2
    else:
        for e, f in ES_ONSETS_EN:
            if core.startswith(e):
                out.append(f)
                i = len(e)
                break
    vowel_before = False
    while i < len(core):
        c, nx = core[i], core[i + 1: i + 2]
        if c == 'u' and not vowel_before and nx and nx in ES_VOWELS and (nx not in 'ơi' or glide):
            out.append('w')  # the glide; the vowel after it is the nucleus
        elif c == 'u' and vowel_before:
            out.append('w')  # final glide
        elif c == 'a' and nx == 'u':
            out.append('ow')  # ao
            i += 1
            vowel_before = True
        elif c == 'i' and vowel_before:
            out.append('ï')  # final glide
        else:
            out.append(ES_TO_EN.get(c, c))
            vowel_before = c in ES_VOWELS
        i += 1
    return ''.join(out) + rest


def es_to_en(fig, text):
    """A pron.es line -> the same figure in the English signs, word by word,
    hand corrections kept; text is the Vietnamese line it figures."""
    syls = [w for w in (re.match(TOKEN, t).group(2) for t in text.split()) if w]
    words = fig.split()
    if len(syls) != len(words):
        syls = [None] * len(words)
    return ' '.join(es_word_to_en(w, s) for w, s in zip(words, syls))


def fill_en(path, write):
    """Add numeral.pron.en and pron.en where a pron.es exists and no pron.en does."""
    lines = open(path, encoding='utf-8').read().split('\n')
    out, added, i = [], [], 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        if line.startswith('numeral: ') or line.startswith('- '):
            j = i + 1
            block = []
            prefix = 'numeral.pron.' if line.startswith('numeral: ') else '  '
            while j < len(lines) and lines[j].startswith(prefix):
                block.append(lines[j])
                j += 1
            text = line.split(': ', 1)[1] if prefix == 'numeral.pron.' else line[2:]
            es = next((b for b in block if b.strip().startswith(('pron.es: ', 'numeral.pron.es: '))), None)
            if es is not None and not any(b.strip().startswith(('pron.en:', 'numeral.pron.en:')) for b in block):
                head, value = es.split(': ', 1)
                new = head.replace('.es', '.en') + ': ' + es_to_en(value, text)
                at = next((k for k, b in enumerate(block) if b.strip().startswith('en:')),
                          block.index(es) if prefix == '  ' else len(block) - 1)
                block.insert(at + 1, new)
                added.append(new.strip())
                if prefix == '  ' and not any(b.strip().startswith('en:') for b in block):
                    print(f'{path}: no en: yet under «{text}»: pron.en put after pron.es')
            out.extend(block)
            i = j
            continue
        i += 1
    if write:
        open(path, 'w', encoding='utf-8').write('\n'.join(out))
    print(f"{path}: {len(added)} lines {'added' if write else 'to add'}")
    if not write:
        print('\n'.join(added))


CASES_EN = {
    # tones: ngang, huyền, sắc, hỏi, ngã, nặng
    'cô': 'koh→', 'chào': 'chow→', 'có': 'kO↑', 'phở': 'fơ✓', 'cũng': 'koong✓', 'việt': 'veeơt↓',
    # onsets
    'bảy': 'băï✓', 'kia': 'keeơ→', 'quá': 'kwa↑', 'trong': 'chOng→', 'da': 'za→', 'gì': 'zee→',
    'giáo': 'zow↑', 'giường': 'zương→', 'rồi': 'zohï→', 'đẹp': 'dehp↓', 'gà': 'ga→', 'ghế': 'gay↑',
    'hai': 'haï→', 'không': 'χohng→', 'lắm': 'lăm↑', 'mời': 'mơï→', 'nhỏ': 'ñO✓', 'ngon': 'ngOn→',
    'nghe': 'ngeh→', 'sách': 'saïk↑', 'xuân': 'swơn→', 'tôi': 'tohï→', 'thích': 'tʰeek↑',
    'vâng': 'vơng→', 'pin': 'peen→',
    # rimes: vowels, diphthongs, final glides, nh / ch, the w glide
    'ăn': 'ăn→', 'cần': 'kơn→', 'em': 'ehm→', 'đi': 'dee→', 'ít': 'eet↑', 'học': 'hOk↓',
    'tiếng': 'teeơng↑', 'muốn': 'mooơn↑', 'của': 'kooơ✓', 'nước': 'nươk↑', 'mưa': 'mươ→',
    'tay': 'tăï→', 'sau': 'săw→', 'đâu': 'dơw→', 'đây': 'dơï→', 'mèo': 'mehw→', 'kêu': 'kayw→',
    'chịu': 'cheew↓', 'nhiều': 'ñeeơw→', 'cứu': 'kưw↑', 'rượu': 'zươw↓', 'gửi': 'gưï✓',
    'người': 'ngươï→', 'vui': 'vooï→', 'cuối': 'kooơï↑', 'anh': 'aïñ→', 'nhanh': 'ñaïñ→',
    'minh': 'meeñ→', 'bệnh': 'bayñ↓', 'lịch': 'leek↓', 'ếch': 'ayk↑', 'hoa': 'hwa→',
    'hoặc': 'hwăk↓', 'khỏe': 'χweh✓', 'thủy': 'tʰwee✓', 'quý': 'kwee↑', 'tuần': 'twơn→',
    'thuế': 'tʰway↑', 'thuở': 'tʰwơ✓', 'chuyện': 'chweeơn↓', 'khuya': 'χweeơ→',
    'ngoài': 'ngwaï→', 'xoay': 'swăï→', 'quần': 'kwơn→', 'uống': 'ooơng↑', 'luca': 'luca→',
    # sentences
    'Chào cô!': 'chow→ koh→!', 'Cảm ơn ông.': 'kam✓ ơn→ ohng→.', 'Không có gì.': 'χohng→ kO↑ zee→.',
    'Cô tìm ai?': 'koh→ teem→ aï→?', 'Mời cô vào!': 'mơï→ koh→ vow→!',
    'Bài thứ nhất': 'baï→ tʰư↑ ñơt↑',
}


def content_pairs():
    """Every distinct (Vietnamese line, pron.es) pair in content/vi."""
    pairs = set()
    for p in sorted((Path(__file__).resolve().parents[2] / 'content' / 'vi').glob('*.txt')):
        text = None
        for line in p.read_text(encoding='utf-8').split('\n'):
            if line.startswith('- ') or line.startswith('numeral: '):
                text = line.split(': ', 1)[1] if line.startswith('numeral: ') else line[2:]
            m = re.match(r'^\s*(?:numeral\.)?pron\.es: (.*)$', line)
            if m and text is not None:
                pairs.add((text, m.group(1)))
    return pairs


def self_test_en():
    bad = [(k, figure_en(k), v) for k, v in CASES_EN.items() if figure_en(k) != v]
    for k, got, want in bad:
        print(f'self-test en: {k} -> {got}, want {want}')
    # the Spanish figure writes oay as uai (xoay suai→, see work/vi/en/followups.md): no es line to convert
    pairs = content_pairs()
    cases = [(k, figure(k)) for k in CASES_EN if k != 'xoay'] + sorted(pairs)
    wrong = [(t, es_to_en(f, t), figure_en(t)) for t, f in cases if es_to_en(f, t) != figure_en(t)]
    for t, got, want in wrong:
        print(f'self-test es_to_en: {t} -> {got}, want {want}')
    return not bad and not wrong, len(pairs)


if __name__ == '__main__':
    base = 'es'
    if '--base' in sys.argv:
        k = sys.argv.index('--base')
        base = sys.argv[k + 1] if k + 1 < len(sys.argv) else ''
        del sys.argv[k:k + 2]
        if base not in ('es', 'en'):
            sys.exit('--base takes es or en')
    if '--test' in sys.argv:
        ok_es = self_test()
        ok_en, n = self_test_en()
        print(f'figure_vi.py: es cases, {len(CASES_EN)} en cases, es_to_en on {n} distinct content/vi lines '
              f"{'ok' if ok_es and ok_en else 'FAILED'}")
        sys.exit(0 if ok_es and ok_en else 1)
    if not self_test():
        sys.exit(1)
    if base == 'en':
        if not self_test_en()[0]:
            sys.exit(1)
        if sys.argv[1:2] == ['--say']:
            print(figure_en(' '.join(sys.argv[2:])))
        else:
            for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
                fill_en(p, '--write' in sys.argv)
    elif sys.argv[1:2] == ['--say']:
        print(figure(' '.join(sys.argv[2:])))
    else:
        n = sum(rewrite(p) for p in sys.argv[1:])
        print(f'{n} pron.es lines changed')
