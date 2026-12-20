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

## Languages

- **Grammar**: [English](grammar/GRAMMAR.md) · [한국어](grammar/GRAMMAR.ko.md) · [Deutsch](grammar/GRAMMAR.de.md) · [Español](grammar/GRAMMAR.es.md) ·
  [日本語](grammar/GRAMMAR.ja.md) · [Français](grammar/GRAMMAR.fr.md) · [Português](grammar/GRAMMAR.pt.md) · [Italiano](grammar/GRAMMAR.it.md) ·
  [中文](grammar/GRAMMAR.zh.md) · [Polski](grammar/GRAMMAR.pl.md) · [Türkçe](grammar/GRAMMAR.tr.md) · [Русский](grammar/GRAMMAR.ru.md)
- **AI prompt**: [English](ai/AI_PROMPT.md) · [한국어](ai/AI_PROMPT.ko.md) · [Deutsch](ai/AI_PROMPT.de.md) · [Español](ai/AI_PROMPT.es.md) ·
  [日本語](ai/AI_PROMPT.ja.md) · [Français](ai/AI_PROMPT.fr.md) · [Português](ai/AI_PROMPT.pt.md) · [Italiano](ai/AI_PROMPT.it.md) ·
  [中文](ai/AI_PROMPT.zh.md) · [Polski](ai/AI_PROMPT.pl.md) · [Türkçe](ai/AI_PROMPT.tr.md) · [Русский](ai/AI_PROMPT.ru.md)

The English files come first; the translations follow them. The examples are the same in every language.

## Licenses

- **Grammar** (`grammar/`) and **open library** (`library/`): [Creative Commons Attribution 4.0 International](LICENSE-docs.md).
- **AI prompt** (`ai/`): [MIT License](LICENSE).
- **Names**: "TonalScript" and "TonalPad" name the TonalScript project. Neither license grants the right to
  use these names or logos for another product. You are welcome to say that your work is *compatible with
  TonalScript*.

The TonalScript editor and its notation, harmony and playback engine are not part of this repository.

## Feedback

Questions, ideas and corrections are welcome as GitHub issues.
