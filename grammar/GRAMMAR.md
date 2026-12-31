# TonalScript grammar

TonalScript writes music as plain text: melody, rhythm, harmony, lyrics, chord charts, guitar TAB and drums.
A TonalScript file is readable in any text editor, can be written by hand or by an AI assistant, and opens in
the [TonalScript editor](https://app.tonalscript.com) as notation and sound.

This is the current grammar, as of TonalScript 0.25.19 (December 2026), and the only one: a form that is not
described here is not TonalScript. Every complete example in a `tonalscript` block was checked with the
TonalScript engine.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Contents: [Document](#1-document) · [Pitch](#2-pitch) · [Rhythm](#3-rhythm) · [Chords and harmony](#4-chords-and-harmony) ·
[Staves](#5-staves-and-layers) · [Lyrics, chords and text](#6-lyrics-chord-charts-and-score-text) ·
[Form](#7-form-and-repeats) · [Octave signs](#8-octave-signs) · [Expression](#9-articulation-and-expression) ·
[Drums](#10-drums-and-percussion) · [Guitar TAB](#11-guitar-tab) · [Options](#12-document-options) ·
[Displayed forms](#13-typed-and-displayed-forms) · [Writing a correct script](#14-writing-a-correct-script)

## 1. Document

A document is a sequence of lines. Tags are written in angle brackets: `<tempo=84>`, `<s>`, `<ly>`.

| Line | Meaning |
| --- | --- |
| `# Title` | Title. `## Subtitle`, `### Composer`, `#### Lyricist`, `##### Arranger` and `###### Copyright` work the same way: write the name alone, one level per line. The first line of each level counts. |
| `<tempo=84> <4/4> <1=C>` | Settings: quarter-note tempo, meter and key. |
| `<m1>` | Starts measure 1 and a new score system. `<m2>`, `<m3>` … start later measures. |
| `<s> 1 2 3 5 \|` | A music line: a staff tag, then notes. |
| any other line of words | Plain text. It never plays and does not appear in the score. |

A line of notes without a tag continues the staff of the line directly above it. After a blank line or a line of
words it is plain text, and so are notes after a tag that stands alone, such as `<drum>`. Such a line does not play,
and the editor names it in a notice. Start every music line with its staff tag, and keep notes out of prose paragraphs.

### Settings

- **Tempo** `<tempo=84>`: quarter notes per minute, 30–240. Tempo words may stand before the number or alone:
  `<tempo=Allegro 120>` prints bold *Allegro* with ♩ = 120, and `<tempo=Andante mosso>` prints the words and
  keeps the tempo already running (60 when it opens the piece). Words start with a letter; a final number is
  always the tempo, so write "Tempo I", not "Tempo 1".
- **Meter** `<3/4>`, `<6/8>`: numerator 1–16, denominator 2, 4, 8 or 16. `<4/4=C>` prints common time as the
  C sign and `<2/2=C/>` prints cut time as ¢; the sign changes only what is printed.
- **Key** `<1=C>`, `<1=F#>`, `<1=Bb>`; minor keys end in `m`: `<1=Am>`, `<1=C#m>`.

A setting placed after a measure tag changes from that measure on, for all staves:
`<m5><tempo=90><3/4><1=G>`. After a blank line and with a staff row right below it, such a line also starts
the passage at that measure, like a bare `<m5>` line: a voice or lyric row first written there, such as `<s.2>`,
begins at measure 5. Between the rows of one passage it only changes the setting.

### Pickup

`<m0>` is a pickup bar with its actual length. `<m1>` follows it.
A drum row starts at `<m1>`, or writes the pickup as a rest of the same length, for example
`<d> 0_ | x x x x |`. Drum hits in the pickup are not supported.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Page breaks

`<page>` starts a new page at the first bar written after it. Write it on its own line above the bar's `<mN>`,
or inside a row before the bar. It only places the page in Paper View, print and PDF: notes, timing, measure
numbers and playback stay the same. A page always starts a new line too. A `<page>` before the first bar or
after the last one does nothing.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Several songs in one script

A `# Title` written below music starts another song when its music starts over: the lines under the title set
a meter, tempo or key, or a staff that already has music is written again without a measure number or from an
earlier one.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

The song above ends with a final barline. The new song starts a new line with its own `#`–`#####` names and
shows its key, meter and tempo again; the `######` copyright line belongs to the whole script. Write `<page>`
above the title for a new page. A `<mN>` names one bar of the whole script, so the numbers count on: the editor
writes `<mN>` under the later title and renumbers that song when the music above grows or shrinks, and the
printed score counts each song from 1 again. Key, meter and tempo carry over until the new song writes its own.
Repeats, D.C. and D.S., and dynamics never reach into another song. All songs share the staves of the script.

A `# ` line is always a name, never a remark. Write remarks as plain lines of words without `#`.

## 2. Pitch

### Numbers: degrees of the key

`1`–`7` are the degrees of the major scale on the key's root, `0` is a rest. In C, `1` is C4 (middle C).

| Write | Meaning |
| --- | --- |
| `1 2 3 4 5 6 7` | In C: C D E F G A B |
| `19` / `18` | One octave up / down. `199` is two octaves up. Each further mark moves one more octave: `1888` is three octaves down. Opposite marks cancel: `198` = `1`. |
| `4#` / `7b` | A semitone up / down. `##` and `bb` are allowed. |
| `0` | Rest |

The same number means the same pitch wherever it appears: in a melody, as the top note of a chord or as its bass.

**Minor keys are literal.** Numbers stay degrees of the parallel major, so the natural minor scale is written
`1 2 3b 4 5 6b 7b`. In A minor a bare `3` is C♯ and `3b` is C. Nothing is lowered automatically.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Letters: note names

The editor can show and edit the same music with note names instead of numbers (**cde** view). Type
lowercase letters the German way, `c d e f g a h`: `h` is B and `hb` is B♭. Uppercase chord names stay international:
`[B]` is B major and `[Bb]` is B♭ major. Bare letters follow the key signature:
in A major, `a h c d e f g` is A B C♯ D E F♯ G♯. Write `♮` for a natural, `#` and `b` for an absolute sharp or
flat. Octave marks `9`/`8` and every rhythm mark work as with numbers.

Numbers are the stored form of a TonalScript file; the editor translates between the two views and switching
never changes the music. Choose whichever you read more easily on screen, but write files, and AI answers, in
numbers: a plain text file written in letters does not play (a bare `d` would even read as the chord d). TAB
letter frets such as `{-dcaba}` are the exception and read the same in a file.

## 3. Rhythm

An unmarked note is a quarter note. Marks follow the pitch.

| Write | Meaning |
| --- | --- |
| `1` | Quarter note |
| `1_` `1__` `1___` | Eighth, sixteenth, 32nd. Each `_` halves the value. |
| `1'` | Dotted: `1'` is a dotted quarter, `1_'` a dotted eighth. |
| `1-` `1--` `1---` | Each `-` adds a quarter: half, dotted half, whole. |
| `1_ 1_~` | Tie: `~` marks the receiving note, which repeats the pitch. |
| `(1_2_3_)` | Triplet: three equal notes in the time of two. |
| `(!1_2_3_)` | The same triplet, printed without its bracket and number. `!` works in every tuplet. |
| `0` `0_` `0-` | Rests take the same marks. |
| `\|` | Barline. `\|\|` is a double bar. |

Short notes written together share a beam: `1_2_3_4_`. A space starts a new beam group: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

## 4. Chords and harmony

### Notes together

Notes inside brackets sound together, written top to bottom or in any order: `[531]` is G E C in C.
The bracket takes rhythm marks after it: `[531]-` is a half note.

### Chord symbols in a staff

An uppercase letter after `[` is a sounding chord symbol: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`.
Use international roots (B is B natural, Bb is B♭). Lowercase letters in brackets are literal notes only in the editor's cde view; in a file write them as numbers
(`[531]`). A major chord with an added sixth is written as the minor seventh chord over the same bass, `[Am7/C]`,
not `[C6]`. Common spellings such as `CM7`, `C^7`, `Cmin7`, `Cø7` and `C°7` are accepted.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Harmonic functions

A function names a chord by its role in the key. Uppercase is major, lowercase minor. The
letters follow German function theory.

| Write | In C major |
| --- | --- |
| `T` `S` `D` | Tonic C, subdominant F, dominant G (major) |
| `t` `s` `d` | C minor, F minor, G minor |
| `DD` / `SS` | Dominant of the dominant (D major) / subdominant of the subdominant (B♭ major) |
| `Tp` `Sp` `Dp` | Relative chords (*Parallelklang*), minor: A minor, D minor, E minor |
| `TP` | A major |
| `Tg` `Dg` | Counter-relative chords (*Gegenklang*): E minor, B minor |
| `N` / `n` | A semitone up: D♭ major / D♭ minor |
| `Dv` | Diminished: B D F |
| `Dvv` | Diminished seventh: B D F A♭. `DV` is the same chord. |

How each letter after the first moves the chord:

| Letter | From a major chord | From a minor chord |
| --- | --- | --- |
| `p` / `P` | root down a minor third | root up a minor third |
| `g` / `G` | root up a major third | root down a major third |
| `N` / `n` | root up a semitone | root up a semitone |
| `v` | root up a major third, diminished | same root, diminished |
| `v` after `v` | adds the diminished seventh | |

A capital relation letter gives a major chord, a small one a minor chord. Rules:

- A path has at most three letters, not counting `v`.
- Only `DD` and `SS` repeat a letter. Another `T`, `S` or `D` starts a new chord: `TSD` is three chords, `T S D`.
- Relation letters do not repeat: `Tpp` is not a chord.
- Rhythm comes after the path: `T_` is an eighth-note chord, `T_S_D_` three eighth-note chords.

**Color and sevenths**, written after the path:

| Write | Chord on C |
| --- | --- |
| `T'` / `T"` | Seventh chord C E G B♭ (C7) / major seventh C E G B (Cmaj7) |
| `T~` | Suspended fourth C F G |
| `T9` | Suspended second C D G |
| `T99` | Augmented C E G♯ |
| `T8` / `T88` | Drop 2 / drop 3 voicing |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–Function–Bass (SFB)

A number before the function is the **top note**; the chord is built below it. A number after the function is the
**bass**. A figure at the end chooses an inversion instead of writing the bass.

| Write | Result in C |
| --- | --- |
| `5T` | C major with G on top: G E C |
| `19T` | C5 on top: C5 G4 E4 |
| `5T1.` | G on top, C4 written in the bass |
| `19T18.` | C5 G4 E4 over C3 |
| `T.` `T,` `T:` `T;` | Bass on the root, third, fifth, seventh |
| `T/` `T\` | Bass on the second, the fourth |

A figure places its bass in the closest register below the chord. A chord has at most four sounding notes.

A top note outside a plain triad completes it: `4T` is a suspended fourth (C F G), `7T` adds the major seventh,
`6T` plays the chord on 6 (A minor, written `6Tp`) and `2T` keeps the third as an added ninth (C E G D).
Explicit marks win: `2T9` is a suspended second.

The harmony lasts as long as the first top note, otherwise the first bass note, otherwise the function's own
rhythm (a quarter by default).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

## 5. Staves and layers

| Tag | Staff |
| --- | --- |
| `<1>` `<2>` `<3>` | General staves, treble clef, in number order |
| `<s>` `<a>` `<t>` `<b>` | Soprano, alto, tenor (treble 8vb), bass |
| `<p>` then `<rh>` and `<lh>` | Piano grand staff with right and left hand |
| `<g>` | Guitar staff with TAB |
| `<d>` / `<r>` | Drum kit / one-line percussion |

A number after the letter names another staff of that kind (`<s2>`, `<rh2>`). A dot adds an independent layer
(voice) on the same staff: `<s.2>`, `<rh.2>`. Instrument tags on their own line choose the sound:
`<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` and others.
On a `<g>` staff the instrument also sets the name, the clef, the TAB tuning and the TAB style: `<g> <lute>` shows French
letters, `<g> <theorbo>` Italian figures, and a melody instrument such as `<g> <cello>` no TAB.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Two hands

The two hands of a keyboard staff (`<rh>` and `<lh>`) pair by themselves. This is the same for every two-hand
instrument: piano, electric piano, organ, harpsichord and the others. Write notes in one hand and bare functions
in the other. A bare function has no written top note and no written bass.

A function in the left hand stands under the right hand's note. The left hand plays a chord a hand can reach:
the bass in the bass range (about E2–D3) and two inner notes close above it, all below the right hand's note.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Here the left hand plays G2 D3 G3 under B4, C3 E3 G3 under A4, D3 F♯3 A3 under G4, and G2 D3 B3 under the
F♯4, which is a passing note: the chord stays a plain tonic.

A function in the right hand stands over the left hand's note. That bass note chooses the inversion (root,
third, fifth or seventh; any other note keeps root position), the right hand plays three upper voices in close
position from F3 upward, and the left hand alone plays the bass.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Here the second `T` sits over E3 and becomes `T,`. A `D` over the seventh (F under G) reads V⁴₂.

- Under a top note, a function without a figure is in root position; a figure or a written bass number still
  chooses the bass. A top note that is not a chord tone (a passing note) only sets the register.
- Where the other hand rests, the chord stays low and plays every chord tone itself.
- Layers pair by number (`<rh.2>` with `<lh.2>`); where the other hand has no layer of that number, its first
  layer is used. Where both hands write functions, nothing pairs.
- Written top notes, written basses, figures and bracket chords stay exactly as written.

Smart voicing (`<voicing=full>`) still chooses among the voicings over a bass. With Smart voicing and
`<doubling=omit>` the upper voices do not repeat the bass note's pitch class, so they never move in octaves with
the bass: a triad keeps its two other tones (over a root bass, third and fifth). `<fifth=omit>` then drops the
fifth only where two upper tones remain, as in a seventh chord (third and seventh).

Chord labels follow the same rule everywhere: when another staff's bass is the seventh of a written chord, the
analysis reads the seventh chord. This also holds when Smart voicing leaves out the chord's fifth.

### Other staves: `bass=` and `top=`

Staves that are not the two hands of one instrument never pair by themselves: choir voices, numbered staves,
guitar layers. There, name the layer to follow in the tag. `bass=` puts each bare function over the note
sounding in the named layer, as a right hand stands over the left; `top=` puts it under the note sounding in
the named layer, as a left hand stands under the right.

```tonalscript
<4/4> <1=C>
<1> 5 4 3 2 | 3 2 2 1 |
<2 bass=b> T-- T | S D T- |
<b> 18 18 18 38 | 48 58 18- |
```

```tonalscript
<4/4> <1=C>
<s> 5 4 3 2 | 1--- |
<a top=s> T S D D | T--- |
```

Write the attribute once; later lines of that layer use the plain tag. A layer takes either `bass=` or `top=`.
Between two hands the attribute is only needed for a pairing other than the automatic one.

Each staff keeps its own timeline. Measure tags line staves up: write `<m2>` before the second measure of each
staff, or put a standalone `<m2>` line before the staves of that system.

## 6. Lyrics, chord charts and score text

Data rows follow the staff they belong to. A target after `:` names the staff explicitly.

| Row | Meaning |
| --- | --- |
| `<ly> …` | Lyrics, one syllable per note. `<ly:s>` targets the soprano, `<ly2:s>` is verse 2. `<ly^:s>` prints the row above the staff. |
| `<ch> …` | Chord symbols shown above the staff. Silent. |
| `<fn> …` | Functions shown as Roman numerals below the bottom staff. Silent. |
| `<tx> … </tx>` | Text on the score, on one line. |
| `<pd> …` | Sustain pedal (piano) or let ring (guitar), one mark per note. Silent data. |
| `<tb:g1> …` | Guitar TAB for staff `g1` (section 11). |

**Lyrics.** Separate syllables with spaces and keep the barlines of the music. A trailing hyphen joins a word
(`Morn- ing`), `_` extends the previous syllable over the next note and `*` skips a note. A `^` after the
verse (`<ly^:s>`, `<ly2^:s.2>`) prints that row above the staff, as for a solo that shares a staff with the choir.

**More verses.** `<ly2:s>` below `<ly:s>` is the second verse, `<ly3:s>` the third. Notes with more than one verse repeat
by themselves (section 7). `<lyric-repeat=off>` in the settings line turns this off: all verses are still printed, and
the repeats you write keep their counts.

**Chord charts.** In a bar of chords only, the chords divide the bar evenly: in 4/4, `[C] [G]` puts G on beat 3.
With a hold, rest or rhythm mark in the bar, chords use note rhythm: an unmarked chord is a quarter, each `-`
holds it a quarter longer and `0` is a quarter rest, so `[C] - - [G]` puts G on beat 4. `·` hides a chord on its
beat. A `<ch>` row is a label only; to hear chords, write them in a staff.

**Barlines in rows.** Lyric, chord, function and pedal rows repeat the barlines of their music. `|`, `||`, `|]`, `|:`,
`:|`, `:|*3`, `|>` and `>|` each count as one barline there, in lyrics even when they touch a word. The music row alone
sets repeats and endings. To print a bar inside a word, put the word in quotation marks: `"a|b"`. An empty bar in a
lyric row skips no notes: write `*` for each note without a word.

**Functions in a chart.** `<fn> T | D' T |` labels I, V⁷, I in C. In a `<fn>` row `D` means the dominant;
in a `<ch>` row `D` is the D major chord. A `<fn>` row keeps the same rhythm as a chord row: `<fn> T - - D |` puts I on
beat 1 and V on beat 4, and `T_` or `D__` shortens a function as on a staff. Brackets in a `<fn>` row are
literal chord symbols; write functions bare.

**Score text.** `<tx> rit. </tx>` on its own line goes on the first measure of the music line above;
`<tx> <m5> a tempo </tx>` names the measure. Inside a music line it marks that beat. Ensemble entries such as
"Tutti", "Solo", "S solo" or "Chor" print in bold, and performance directions such as "cresc.", "dim.", "rit.",
"poco a poco cresc." or "(cresc.)" in italic.

**Pedal.** A `<pd>` row holds one mark per note attack: `P` presses the sustain pedal at that note (written
again while it is down, it changes the pedal), `*` releases it after that note and `-` leaves it as it is.
`|` may separate bars. On a piano both hands share the pedal and it prints as Ped. brackets; on a guitar staff the
same row lets the notes ring. Playback, MIDI export and MIDI out follow it (CC64). It never changes the notes. On organ,
harpsichord and other keyboards without a sustain pedal the row is kept but hidden and silent.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Multi-line rows.** A lyric, chord or pedal row closed with its own tag and a slash may wrap over several
lines and reads as one row: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Staff tags
never close. A TAB row wraps without a closing tag: an untagged line directly below it that starts with a TAB
shape continues the same row (section 11).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

## 7. Form and repeats

| Write | Meaning |
| --- | --- |
| `\|: … :\|` | Repeat once (two passes) |
| `:\|*3` | Three passes in all (2–16) |
| `\|>` … `:\|` | First ending. The second ending follows the repeat sign; `>\|` closes a longer second ending, `>\|\|` with a closed bracket. |
| `%` | Repeat the previous measure, alone in its bar; also in drum rows |
| `\|\|` | Double bar |
| `\|]` | Final barline |
| `<m8><d.c. al fine>` | Jumps at a measure: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Section A from measure 1. `@[>ABBA]` sets the playing order. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Verse repeats.** For each voice of a song, the automatic repeat runs from the first bar with two or more verses on
one note to the last such bar, with all the bars in between. Overlapping passages in different voices share one
repeat. The largest number of verses on a single note sets the number of passes, up to 16. A written repeat takes
priority where it overlaps a different range of bars. Over the same range the higher count applies, but first and
second endings keep the written count. Here the music plays twice, once for each verse:

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

A tie (`~`) on the first note of the second ending continues the note written before the first ending, not the
last note of the first ending. Here both endings hold the C of the second bar:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

## 8. Octave signs

`<+8>` plays the following music of that staff an octave higher and draws 8va; `<-8>` an octave lower with 8vb.
`<+0>` returns to the normal register. Signs replace each other and never stack; they have no closing tag.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

## 9. Articulation and expression

A slur encloses two or more notes in single stars. Every other mark is a brace prefix written directly before the
note, chord or function it marks. Prefixes stack: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Write | Meaning |
| --- | --- |
| `*1_2_ 3*` | Slur |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, accent, marcato, fermata |
| `{ppp}` … `{fff}` | Dynamics: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Editorial dynamic: plays like the plain one and prints in parentheses |
| `3 {br}4` | Breath mark after 3: write it before the note that follows the breath |
| `3 {cs}4` | Caesura after 3, written the same way |
| `{ap}[531]` | Arpeggiated chord |
| `{2}1` `{32}1` | Grace notes before the note |
| `*{2}3*` | Slur from the grace note to its main note; the stars enclose just this pair |
| `{tr}3` | Trill with the scale's upper neighbour; `{tr#}` / `{trb}` alter it |
| `{mo}` / `{mo/}` | Upper / lower mordent |
| `{tm}` `{tm/}` `{tm//}` | Tremolo in 32nds, eighths, sixteenths |
| `{tn}5` / `{tn/}5` | Turn / inverted turn; `{tn#}` / `{tnb}` alter the upper neighbour |
| `{cr}1` … `{/cr}4` | Crescendo hairpin; `{/cr}` closes it before the note where it stops |
| `{dim}1` … `{/dim}4` | Diminuendo hairpin, closed the same way |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Accent dynamics on one note; `{fp}` continues piano |
| `{fe}0` `{f}0` | A fermata or a dynamic on a rest |
| `{ca}4` / `{(ca)}4` | Courtesy accidental, plain or in parentheses; the sound is unchanged |
| `{f0}` … `{f5}` | Finger number (0 = open string); on a chord one digit per note from the bottom: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Circled string number; `{f2}{s3}5` combines both |
| `·` `·_` `·'` | Invisible rest: keeps a layer's time and prints nothing, also inside a tuplet: `(1_·_3_)` |

Accents play louder and staccato notes half as long. Solo strings, woodwinds and brass shape both as players do: a
staccato note springs up and falls away, an accent starts strongly and settles. A hairpin also ends before the next
dynamic or hairpin of its part. A dynamic sounds in its own voice; a voice with no dynamics of its own follows the
marks of the other voices on its staff. `<groove=swing>` or `<groove=inegal>` changes the performance, not the
notation. Swing delays every note that starts on an off-beat eighth, also after a dotted note, a tie or a rest.

In the cde view, a complete mark code comes before a grace note: `{f}g` is a forte G. Write the grace note F as `{f_}g`.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**More keyboard marks.** These signs come from printed keyboard editions. The ornaments use the notes of the key and
fit inside the written note.

| Write | Meaning (example notes in C) |
| --- | --- |
| `{mo~}5` | A longer upper mordent: G A G A G |
| `{mo+}5` | An upper mordent that ends from below: G A G F G |
| `{upprall}5` | From the lower neighbour, then twice from above: F G A G A G |
| `{upmordent}5` | The same with one more rise from below: F G A G A G F G |
| `{downprall}5` | From above, through the lower neighbour: A G F G A G |
| `{downmordent}5` | The same with one more rise from below: A G F G A G F G |
| `{prallmordent}5` | Twice from above, then once from below: A G A G F G |
| `{downprall+}5` | `{downprall}` with the lower neighbour a semitone higher: A G F♯ G A G |
| `{prallmordent+}5` | `{prallmordent}` with both neighbours a semitone higher: A♯ G A♯ G F♯ G |
| `{mordentturn}5` | A lower mordent, then a delayed turn |
| `5 {lateturn+}5~` | A turn on a tied note: the note is held for the first third, then turns with both neighbours a semitone higher |
| `{ap+}[531]` | One roll from the lowest to the highest note through both hands; write it on the chord of each hand |
| `{lowerstaff}58` | In `<rh>`: prints the note on the left-hand staff. The right hand still plays it. |
| `:\|{fe}` | A fermata above and below the repeat barline of a keyboard part. It is only printed; no note gets longer. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Ranges.** A closer after the last note turns `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` or `{fe}` into a range over
every note up to the closer: `{st}1 2 3 4{/st}`. A prefix without its own closer still marks one note. Ranges may
cross bars and stack: `{st}{ac}1 2{/ac} 3{/st}`. Dynamics have no range form, since a dynamic lasts until the next.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

**Cue notes** are played but not sung, such as an introduction written in a vocal staff. `{cu}` … `{/cu}` prints
them at normal size and `{cu-}` … `{/cu-}` small. They play on piano, Chimera never sings them, and lyric rows skip
them, so the lyrics need no `*` for them. Where cue notes overlap sung notes, write them in another layer
(`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` and `{cs}` belong to the previous note of the staff and need a note after them; they do not change the
timing. A choir passage with tempo words, an editorial dynamic, a breath, a caesura and lyrics above the staff:

```tonalscript
# Evening Song
<tempo=Andante 72> <4/4> <1=C>
<m1>
<s> <vocal> {(p)}3 3 4 5 | 5 4 3 {br}2 | 1 1 2 3 | {fe}2- {cs}1- |
<ly:s> Day is end- ing, | night is com- ing, | rest now, lit- tle | one, sleep. |
<tx> Tutti </tx>

<m5><tempo=Più mosso 96>
<s> {mf}3 3 4 5 | 5 4 3 2 | 1 1 2 3 | 2' 1_ 1- |
<s.2> 1 1 2 3 | 3 2 1 78 | 1 1 78 1 | 78' 1_ 1- |
<ly^:s> La la la la | la la la la | la la la la | la la la. |
```

## 10. Drums and percussion

`<d>` is a drum kit, `<r>` a one-line percussion staff. On `<d>` each instrument is a letter; numbers 1–9 type the same
letters.

| Key | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Letter | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Sound | kick | snare | closed hi-hat | low tom | mid tom | high tom | crash | ride | open hi-hat |

Uppercase adds an accent (`S`). `[kx]` hits together, `(k_s_x_)` is a triplet, `{s}s` a grace hit,
`{tm}s` a roll and `0` a rest. `·` keeps a beat silent without drawing a rest. `<ly:d>` writes sticking such as `R L R L`.
Other strikes: `sb` ghost snare, `s#` cross-stick, `kb` acoustic bass drum, `xb` pedal hi-hat, `r#` ride
bell, `c#` splash and `rb` China cymbal.

On `<r>` the numbers are percussion instruments. Each number has two more sounds, with `b` or `#` after it:

| Number | alone | with `b` | with `#` |
| --- | --- | --- | --- |
| `1` | maracas | cabasa | vibraslap |
| `2` | cowbell | low agogo | high agogo |
| `3` | open triangle | muted triangle | low conga |
| `4` | high bongo | low bongo | open high conga |
| `5` | short güiro | muted high conga | long güiro |
| `6` | high wood block | low wood block | high timbale |
| `7` | hand clap | short whistle | long whistle |
| `8` | claves | muted cuica | low timbale |
| `9` | tambourine | muted tambourine | open cuica |

The kit letters work on `<r>` too, and `t` is a tambourine there. On `<d>`, write a percussion instrument by its name in
braces, such as `{claves}`, `{hi-bongo}` or `{hand-clap}`.

**Marks.** Both rows take `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` and the dynamics, hairpins and ranges of section 9:
`{mf}c--- | {f}c--- |` or `{st}1 2{/st} {ac}8 {fe}0 |`. An accent makes the same sound louder. Slurs and pitch ornaments
such as `{tr}` do not belong here.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

## 11. Guitar TAB

A TAB row holds exact strings and frets. A shape in braces lists the strings from the lowest (string 6) to the
highest (string 1); `-` leaves a string silent, `x` is a muted attack. Frets 0–11 are `0123456789AB`; a dot above
adds 12.

Type `_` or `__` after a TAB shape. Script puts one or two lines under each played fret or muted `x`.
For example, `{-3----}_` becomes `{-3̲----}` and `{0--23-}__` becomes `{0̳--2̳3̳-}`.
Type `_'` for a dotted eighth. One apostrophe follows the closing brace, as in `{-3̲----}'` or `{-3̲2̲0̲1̲0̲}'`.
For a dotted quarter, write `{x32010}'`. A hold comes last, as in `{x32010}'-`.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` and `<capo=2>` set the instrument before the TAB. In the cde view the same frets
are written with letters (`{-dcaba}`). The complete TAB grammar, including lutes and paired courses, is in the
editor's TAB reference.

A TAB row may wrap: a line directly below it that starts with a shape continues the row without a new tag. A
short brace such as `{ff}` or `{2}` at the start of a line is an expression or grace prefix, not a shape.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Two dots above add 24. A number before a shape pins that note to
those strings: `<tb:g1> 1{----1-} 3{----5-} |`.

On a guitar staff, finger and string numbers (section 9) guide the automatic TAB: `{f0}` asks for an open string,
`{f1}`–`{f4}` for a fretted note and `{sN}` for string N. Written TAB positions are not moved.

## 12. Document options

| Tag | Effect |
| --- | --- |
| `<voicing=full>` | Smart voicing: functions choose smooth voice leading across a phrase. Written top and bass notes stay fixed. |
| `<voicing=off>` | Default: every function uses its close voicing under its top note. If four voices cannot hold every tone, the perfect fifth is left out first, then the root of a seventh chord. The third and seventh stay, and a notice says that a tone is missing. |
| `<fifth=omit>` / `<fifth=keep>` | Smart voicing may drop the perfect fifth / keeps it |
| `<doubling=omit>` / `<doubling=allow>` | No repeated pitch classes in the inner voices / doubles allowed |
| `<third=omit>` | Power-chord voicing |
| `<temperament=just>` | Playback tuning: `equal` (default), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 in Hz, 380–480 (default 440) |

Without the fifth, doubling and third tags, Full voicing keeps complete chords. Once you write one of them, write both `fifth` and
`doubling` so the result is explicit.

## 13. Typed and displayed forms

The editor shows some marks as combining symbols. Both spellings mean the same thing, and files can use either.

| Typed | Displayed |
| --- | --- |
| `19` / `18` | `1̇` / `1̣` |
| `4#` / `7b` | `4̸` / `7̶` |
| `1_` / `1__` | `1̲` / `1̳` |
| `{-3----}_` / `{-32010}_'` | `{-3̲----}` / `{-3̲2̲0̲1̲0̲}'` |
| `Dv` | `D̸` |
| `T9` / `T99` | `Ṫ` / `T̈` |
| `T8` / `T88` | `Ṭ` / `T̤` |
| `T~` | `T̃` |
| `Dvv` / `DV` | `D̸v` |
| `T'` / `T"` | `T’` / `T”` |

An accidental is stored as one combining stroke in the accidental position, whatever order it was typed in:
`4#9`, `49#` and `4̇#` all become `4̸̇`; `3b9` becomes `3̶̇`. To search a saved file for sharps or flats, search
for the stroke (U+0338 sharp, U+0336 flat). Text pasted in composed Unicode form, such as `ḃ` or `ḅ`, reads as
`b` with the combining octave dot.

## 14. Writing a correct script

This section collects the mistakes people and AI assistants make most often, with the rule that avoids each.

### Which octave a number is in

The plain numbers `1`–`7` lie in one octave. It starts on the key's root, which lies at or above middle C (C4)
and below C5. `8` and `9` after a number move it down or up an octave; they are never degrees.

| Key | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| A minor (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

No staff shifts the register for you: `1` on `<b>` or `<lh>` is the same pitch as `1` on `<s>`. Write the bass and
the left hand with `8` or `88`. Typical ranges, in key-C numbers: soprano `1`–`59` (C4–G5), alto `58`–`29`
(G3–D5), tenor `18`–`5` (C3–G4), bass `388`–`1` (E2–C4); piano left hand about `188`–`1` (C2–C4). Chord symbols
written in a staff (`[C]`, `[Am]`) sound around middle C on every staff, so a left hand or bass is written with
numbers instead.

### Counting a bar

Count every bar in quarter notes. It must equal the meter: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3,
9/8 = 4½, 12/8 = 6. Only the pickup `<m0>` is shorter.

| Bar in 4/4 | Count | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | correct |
| `3- 2 1-` | 2 + 1 + 2 = 5 | one beat too many |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | correct |

In 6/8 a beat is a dotted quarter: `1' 2'`, `1_2_3_ 4_5_6_` and `1--` are full bars.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Lyrics that fit

In each bar, the syllables plus `_` and `*` must equal the notes of that bar; rests and the second note of a tie
take no syllable. Keep the barlines of the music in the lyric row. Korean, Japanese and Chinese take one character
per note, separated by spaces.

### Endings

`|>` marks only the start of the first ending, which closes with `:|`. The second ending starts right after
that repeat sign and has no opening mark: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Only a second ending
longer than one bar needs `>|` (or `>||`) at its end. A tie into the second ending (`~` on its first note)
continues the note before `|>`.

### Guitar

A TAB row is the whole guitar part: it prints notation and TAB and it sounds. Do not write the same chords
again in a `<g>` staff line, or the guitar plays them twice. In a shape, `-` is a string that is not played and
`x` is a muted, percussive hit: an open D chord is `{--0232}`, not `{xx0232}`.

### A short checklist

1. A settings line with tempo, meter and key; minor keys end in `m`.
2. Every music line starts with its staff tag; `<p>`, `<guitar>` and `<drum>` stand alone on their line.
3. Every bar of every staff adds up to the meter, and all staves of a system have the same number of bars.
4. Bass and left hand use `8` or `88`; voices keep their order and range.
5. In minor keys, `3b`, `6b` and `7b` for the natural minor; `7` only for the leading tone.
6. Lyrics fit the notes bar by bar.

---

TonalScript grammar © 2026 the TonalScript project. This document is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
You may share and adapt it, also commercially, with attribution. The names "TonalScript" and "TonalPad" are not
licensed by it.
