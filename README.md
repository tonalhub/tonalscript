# TonalScript — grammar, AI prompt and open library

[TonalScript](https://tonalscript.com) is a text language for music: melody, rhythm, harmony, lyrics, chord
charts, guitar TAB and drums, written as plain text and turned into notation and sound by the
[TonalScript editor](https://app.tonalscript.com).

This repository is part of [TonalHub](https://tonalhub.github.io), where the TonalScript project publishes
its open materials.

| | What it is | License |
| --- | --- | --- |
| [**Grammar**](grammar/GRAMMAR.md) | The TonalScript language: notes, rhythm, chords and functions, staves, lyrics, form, drums and TAB. | CC BY 4.0 |
| [**AI prompt**](ai/AI_PROMPT.md) | A prompt that teaches ChatGPT, Claude, Gemini and other assistants to write TonalScript. | MIT |
| [**Open library**](library/README.md) | 117 files for harmony and accompaniment: four-part models, chord progressions for TonalPad, keyboard and guitar patterns, drum grooves and public-domain songs with accompaniment. | CC BY 4.0 |

```tonalscript
# Morning Light
<tempo=84> <4/4> <1=C>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Numbers are degrees of the key, so the same text plays in any key; `_` halves a note, `-` adds a beat,
`[C]` is a chord, and `5T` is a C major chord with G on top. The [grammar](grammar/GRAMMAR.md) explains the rest.

To play TonalScript chords live, try [TonalPad](https://github.com/tonalhub/tonal-pad)
([open it](https://tonalhub.github.io/tonal-pad/)).

Auf Deutsch · [Vollständige Grammatik](grammar/GRAMMAR.de.md) · [Vollständiger KI-Prompt](ai/AI_PROMPT.de.md)

한국어로 읽기 · [문법 전문](grammar/GRAMMAR.ko.md) · [AI 프롬포트 전문](ai/AI_PROMPT.ko.md)

Español · [Gramática](grammar/GRAMMAR.es.md) · [Prompt para IA](ai/AI_PROMPT.es.md)

日本語 · [文法](grammar/GRAMMAR.ja.md) · [AI プロンプト](ai/AI_PROMPT.ja.md)

Français · [Grammaire](grammar/GRAMMAR.fr.md) · [Prompt pour IA](ai/AI_PROMPT.fr.md)

Português (Brasil) · [Gramática](grammar/GRAMMAR.pt.md) · [Prompt para IA](ai/AI_PROMPT.pt.md)

Italiano · [Grammatica](grammar/GRAMMAR.it.md) · [Prompt per IA](ai/AI_PROMPT.it.md)

简体中文 · [语法](grammar/GRAMMAR.zh.md) · [AI 提示词](ai/AI_PROMPT.zh.md)

Polski · [Gramatyka](grammar/GRAMMAR.pl.md) · [Prompt dla AI](ai/AI_PROMPT.pl.md)

Türkçe · [Sözdizimi](grammar/GRAMMAR.tr.md) · [YZ istemi](ai/AI_PROMPT.tr.md)

Русский · [Грамматика](grammar/GRAMMAR.ru.md) · [Промпт для ИИ](ai/AI_PROMPT.ru.md)

## Licenses

- **Grammar** (`grammar/`) and **open library** (`library/`): [Creative Commons Attribution 4.0 International](LICENSE-docs.md).
- **AI prompt** (`ai/`): [MIT License](LICENSE).
- **Names**: "TonalScript" and "TonalPad" name the TonalScript project. Neither license grants the right to
  use these names or logos for another product. You are welcome to say that your work is *compatible with
  TonalScript*.

The TonalScript editor and its notation, harmony and playback engine are not part of this repository.

## Feedback

Questions, ideas and corrections are welcome as GitHub issues.
