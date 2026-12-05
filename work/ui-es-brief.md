You translate the app's interface into Spanish, in the repository
/home/plugga404/Documents/VS_files/personal/projects/lingua-onde.

content/ui/it.txt is the Italian table: pairs of lines, English then
Italian, separated by blank lines; `#` lines are comments; `\n` stands for a
line break. Its format is in content/FORMAT.md and src/i18n.rs.

Write content/ui/es.txt with exactly the same entries in the same order:
the same English first line of each pair, unchanged character for
character, and a Spanish second line. Keep the comments (translated or not).

Spanish rules:
- Neutral Spanish, tú to the learner, short and clear like an app (Apple
  style): "Continuar", "Más tarde", "Ajustes".
- Keep every place marker exactly: {0}, {1}... (same numbers, same count),
  every `\n`, emoji and symbol (▶ ✔ ⟳ 🔈 ＋ … →), and Markdown asterisks.
- The method's own names: Foundation = "Fundamentos", Perfectionnement =
  "Perfeccionamiento", Mastery = "Maestría"; "second wave" / "active wave" =
  "segunda ola" / "ola activa"; Review = "Repaso"; "The book" = "El libro";
  "My lessons" = "Mis lecciones"; Settings & voices = "Ajustes y voces".
  Look at how the Italian line handles each entry and say the same in
  Spanish; where the English names a language, use its Spanish name.
- Plural pairs: where the English has "{0} lesson" and "{0} lessons" as two
  entries, translate each.

Check: every English line of it.txt appears once in es.txt, in the same
order; es.txt has as many lines as it.txt. You may compare with
`diff <(grep -v '^#' content/ui/it.txt | awk 'NR%3==1') <(grep -v '^#' content/ui/es.txt | awk 'NR%3==1')`.

Strict limits: create only content/ui/es.txt. Touch nothing else. No git,
no cargo. Report briefly: number of entries, anything unsure.
