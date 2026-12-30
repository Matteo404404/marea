//! Arabic for the voice: a text of the lessons as the engine must be given it
//! to say what is written, no more and no less.
//!
//! Our text writes the vowels that are said, and leaves the last letter bare
//! where nothing follows it. The engine reads by letter: it says every ة as t,
//! the article in full after a vowel, hamzat al-waṣl always. So each word is
//! spelled out here as it sounds in its sentence.

const FATHA: char = '\u{064E}';
const DAMMA: char = '\u{064F}';
const KASRA: char = '\u{0650}';
const SHADDA: char = '\u{0651}';
const SUKUN: char = '\u{0652}';
/// The small alif of هٰذَا.
const SMALL_ALIF: char = '\u{0670}';
/// No sign on the letter.
const BARE: char = '\0';
/// The letters that take in the l of the article.
const SUN: &str = "تثدذرزسشصضطظلن";

/// A letter with its šadda and its vowel (or sukūn, or tanwīn).
#[derive(Clone, Copy, PartialEq, Debug)]
struct Letter {
    c: char,
    double: bool,
    vowel: char,
}

fn letter(c: char, vowel: char) -> Letter {
    Letter { c, double: false, vowel }
}

fn is_sign(c: char) -> bool {
    matches!(c, '\u{064B}'..='\u{0652}' | SMALL_ALIF)
}

/// Is the text written with its vowels, as the lessons are? A tanwīn alone
/// (شكرًا) is common in plain texts too.
pub fn vowelled(text: &str) -> bool {
    let vowels = text.chars().filter(|&c| matches!(c, FATHA | DAMMA | KASRA | SUKUN)).count();
    vowels * 6 >= text.chars().filter(|&c| matches!(c, '\u{0621}'..='\u{064A}')).count()
}

/// The words in full, one after the other; the rest of the text as it is.
pub fn spoken(text: &str) -> String {
    if !vowelled(text) {
        return text.to_string();
    }
    let mut out = String::new();
    // Did the word before end in a vowel, with no pause since?
    let mut link = false;
    let mut rest = text;
    while let Some(c) = rest.chars().next() {
        if !matches!(c, '\u{0621}'..='\u{063A}' | '\u{0641}'..='\u{064A}' | '\u{0671}') {
            out.push(c);
            link = link && c.is_whitespace();
            rest = &rest[c.len_utf8()..];
            continue;
        }
        let end = rest.find(|c| !matches!(c, '\u{0621}'..='\u{0652}' | SMALL_ALIF | '\u{0671}')).unwrap_or(rest.len());
        let word = letters(&rest[..end]);
        for l in sounds(&word, link) {
            out.push(l.c);
            // The engine wants the šadda before the vowel.
            out.extend(l.double.then_some(SHADDA));
            out.extend((l.vowel != BARE).then_some(l.vowel));
        }
        let last = word.len() - 1;
        link = matches!(word[last].vowel, FATHA | DAMMA | KASRA | SMALL_ALIF) || matches!(word[last].c, 'ا' | 'آ') || is_long(&word, last);
        rest = &rest[end..];
    }
    out
}

fn letters(word: &str) -> Vec<Letter> {
    let mut out: Vec<Letter> = Vec::new();
    for c in word.chars() {
        match out.last_mut() {
            Some(l) if c == SHADDA => l.double = true,
            Some(l) if is_sign(c) => l.vowel = c,
            _ if c == 'ـ' => {}
            _ => out.push(letter(if c == 'ٱ' { 'ا' } else { c }, BARE)),
        }
    }
    out
}

/// The letter at `i` only lengthens the vowel before it.
fn is_long(w: &[Letter], i: usize) -> bool {
    let before = i.checked_sub(1).map_or(BARE, |j| w[j].vowel);
    !w[i].double && w[i].vowel == BARE && matches!((w[i].c, before), ('ا' | 'ى', _) | ('و', DAMMA) | ('ي', KASRA))
}

fn sounds(word: &[Letter], mut link: bool) -> Vec<Letter> {
    const ALIF: Letter = Letter { c: 'ا', double: false, vowel: BARE };
    const LAM: Letter = Letter { c: 'ل', double: false, vowel: BARE };
    let w = word;
    let n = w.len();
    // Our article has no sukūn: الْعَبْ is a verb.
    let article = |k: usize| k + 2 < n && w[k] == ALIF && w[k + 1] == LAM;
    // An alif before two consonants: hamzat al-waṣl.
    let joined = |k: usize| k + 2 < n && w[k] == ALIF && (w[k + 1].double || w[k + 1].vowel == SUKUN);
    let small = |k: usize, of: &str| of.contains(w[k].c) && !w[k].double && matches!(w[k].vowel, FATHA | KASRA);
    let mut out = Vec::new();
    let mut i = 0;
    // و ف ب ك ل written onto the word, where they change how it begins.
    while i < 2 && i + 1 < n && small(i, "وفبكل") {
        let and = "وف".contains(w[i].c);
        let another = and && i == 0 && n > 3 && small(1, "بكل") && (article(2) || w[1].c == 'ل' && w[2] == LAM);
        if !(article(i + 1) || joined(i + 1) && (and || w[i + 2].vowel == SUKUN) || another) {
            break;
        }
        out.push(w[i]);
        link = true;
        i += 1;
    }
    let absorbs = |l: Letter| l.double && SUN.contains(l.c);
    if i + 3 < n && w[i] == letter('ل', KASRA) && w[i + 1] == LAM {
        // لِلْمُدِير, لِلدُّكْتُور
        out.push(w[i]);
        if !absorbs(w[i + 2]) {
            out.push(letter('ل', SUKUN));
        }
        i += 2;
    } else if article(i) {
        if !link {
            out.push(letter('أ', FATHA));
        }
        let first = w[i + 2];
        if first == ALIF {
            // الاسْم
            out.push(letter('ل', KASRA));
            i += 1;
        } else if !absorbs(first) {
            out.push(letter('ل', SUKUN));
        }
        i += 2;
    } else if w[i] == ALIF && i + 1 < n && (i == 0 || joined(i)) {
        if !link {
            let v = link_vowel(&w[i..]);
            out.push(letter(if v == KASRA { 'إ' } else { 'أ' }, v));
        }
        i += 1;
    }
    let start = out.len();
    out.extend_from_slice(&w[i..]);
    let rest = &out[start..];
    let is = |k: usize, c: char| rest.get(k).is_some_and(|l| l.c == c);
    if is(0, 'أ') && is(1, 'و') && is(2, 'ل') && rest[1].vowel == BARE && (rest[2].vowel == SMALL_ALIF || is(3, 'ئ')) {
        out.remove(start + 1); // أُولٰئِكَ
    } else if is(0, 'م') && is(1, 'ا') && is(2, 'ئ') && rest[0].vowel == KASRA {
        out.remove(start + 1); // مِائَة
    }
    // The end of the word.
    let last = out.len() - 1;
    let l = out[last];
    if l == letter('ة', BARE) {
        // جَرِيدَة: -ah, as at a pause; with the -a alone the voice swallows it.
        out[last] = letter('ه', SUKUN);
    } else if l == ALIF && last > 0 && out[last - 1].c == 'و' && matches!(out[last - 1].vowel, BARE | DAMMA | SUKUN) {
        out.pop(); // كَتَبُوا
    } else if l.vowel == BARE && !l.double && l.c != 'آ' && !is_long(&out, last) {
        out[last].vowel = SUKUN;
    }
    // -an, -un, -in with their n: the engine misreads the signs after some letters.
    let mut full: Vec<Letter> = Vec::new();
    for l in out {
        let v = match l.vowel {
            '\u{064B}' => FATHA,
            '\u{064C}' => DAMMA,
            '\u{064D}' => KASRA,
            _ => {
                let silent = matches!(l.c, 'ا' | 'ى') && l.vowel == BARE && full.last() == Some(&letter('ن', SUKUN)) && word.iter().any(|x| x.vowel == '\u{064B}');
                if !silent {
                    full.push(l);
                }
                continue;
            }
        };
        full.push(Letter { vowel: v, ..l });
        full.push(letter('ن', SUKUN));
    }
    full
}

/// The vowel of hamzat al-waṣl at the start of what is said: a in الَّذِي, i in
/// اسْم, u before a letter with u (اكْتُبْ), but امْشُوا, whose u is only the ending's.
fn link_vowel(w: &[Letter]) -> char {
    if w[1].c == 'ل' && w[1].double {
        return FATHA;
    }
    let bare: String = w.iter().map(|l| l.c).collect();
    if ["ابن", "اسم", "اثن", "امر"].iter().any(|s| bare.starts_with(s)) && !bare.ends_with('ر') {
        return KASRA;
    }
    if bare.chars().count() == 5 && bare.ends_with("وا") && !["ادع", "ارج", "اشك", "اعف", "اتل", "ادن"].iter().any(|s| bare.starts_with(s)) {
        return KASRA;
    }
    let next = if w[1].double { Some(&w[1]) } else { w.get(2) };
    if next.is_some_and(|l| l.vowel == DAMMA) { DAMMA } else { KASRA }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn the_voice_is_given_what_is_said() {
        for (text, want) in [
            // The article: whole at the start, joined after a vowel, taken in by the sun letters.
            ("الدَّرْسُ الأَوَّل", "أَدَّرْسُ لْأَوَّلْ"),
            ("هٰذَا البَيْت كَبِير، وَالبَيْت", "هٰذَا لْبَيْتْ كَبِيرْ، وَلْبَيْتْ"),
            ("كَتَبُوا رِسَالَة لِلدُّكْتُور وَلِلمُدِير", "كَتَبُو رِسَالَهْ لِدُّكْتُورْ وَلِلْمُدِيرْ"),
            ("فِي السُّوق، بِالقَلَم", "فِي سُّوقْ، بِلْقَلَمْ"),
            ("اللّٰهُ، لِلّٰه، إِنْ شَاءَ اللّٰه! وَالَّتِي", "أَلّٰهُ، لِلّٰهْ، إِنْ شَاءَ لّٰهْ! وَلَّتِي"),
            // ة alone and linked.
            ("عُلْبَةَ شَاي وَجَرِيدَة.", "عُلْبَةَ شَايْ وَجَرِيدَهْ."),
            // Hamzat al-waṣl.
            ("مَا اسْمُك؟ اسْمِي كَرِيم. اكْتُبْ! امْشُوا! ادْعُوا", "مَا سْمُكْ؟ إِسْمِي كَرِيمْ. أُكْتُبْ! إِمْشُو! أُدْعُو"),
            ("الاسْم وَاجْتِمَاع، الْعَبْ", "أَلِسْمْ وَجْتِمَاعْ، إِلْعَبْ"),
            // The endings that are written, and the words whose letters are not all said.
            ("شُكْرًا، مُسْتَشْفًى، كِتَابٌ", "شُكْرَنْ، مُسْتَشْفَنْ، كِتَابُنْ"),
            ("أُولٰئِكَ، مِائَة، مِصْرِيّ", "أُلٰئِكَ، مِئَهْ، مِصْرِيّ"),
            // Words that only look like those.
            ("وَلَد وَبَاب كَافَّة، بَاب", "وَلَدْ وَبَابْ كَافَّهْ، بَابْ"),
        ] {
            // The files may have the vowel before the šadda or after it.
            let turned: String = text.replace("\u{64e}\u{651}", "\u{651}\u{64e}").replace("\u{64f}\u{651}", "\u{651}\u{64f}").replace("\u{650}\u{651}", "\u{651}\u{650}");
            assert_eq!(spoken(text), spoken(&turned));
            let signs = |s: &str| s.replace("\u{64e}\u{651}", "\u{651}\u{64e}").replace("\u{64f}\u{651}", "\u{651}\u{64f}").replace("\u{650}\u{651}", "\u{651}\u{650}").replace("\u{670}\u{651}", "\u{651}\u{670}");
            assert_eq!(spoken(text), signs(want), "{text}");
        }
        assert_eq!(spoken("Buongiorno, 你好."), "Buongiorno, 你好.");
        // A text without vowels is left to the engine, which adds them.
        assert_eq!(spoken("شكرًا، أنا أريد جريدة."), "شكرًا، أنا أريد جريدة.");
        assert!(vowelled("البَاب") && vowelled("شَاي"));
    }
}
