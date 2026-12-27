# TonalScript open library

117 TonalScript files for learning and teaching harmony and accompaniment: four-part harmony models, chord progressions, accompaniment patterns for keyboard and guitar, drum grooves and public-domain songs with a written accompaniment. Every file is plain text in Markdown. Copy a whole file into the [TonalScript editor](https://app.tonalscript.com) to see the notation and hear it.

Finished pieces to read and hear are in [TonalLibrary](https://library.tonalscript.com/). That score library is separate and not open-licensed.

## How the files were made

The TonalScript project generated these files from its own rules and read every one with the TonalScript engine (last check: 0.25.17), with no warnings. The four-part models are checked for parallel fifths and octaves, voice crossing, wide spacing, voice ranges and doubled leading tones; every chord symbol is checked against the chord its function plays.

They are drafts: nobody has reviewed them by ear yet. The song melodies follow the printed editions named in each Source line; Arirang follows the common version, as its Source line explains. Corrections are welcome as [GitHub issues](https://github.com/tonalhub/tonalscript/issues).

## File format

```
# Title
Level N · Instrument · Unit ID

What the example shows and how to use it.

<tempo=…> <meter> <1=key>
<m1>
…the music…
```

Notes are scale degrees of the key in `<1=…>`: change that one tag to transpose a file. The files use the typed (ASCII) form: `8` lowers and `9` raises a note by an octave, `_` is an eighth note, `__` a sixteenth, `'` a dot and `-` holds a note for one more beat. The editor shows the same text with octave dots and underlines.
The [grammar](../grammar/GRAMMAR.md) explains every tag.

Units name the topic of a harmony course; every unit used by a file is listed:

| Unit | Topic |
| --- | --- |
| R1 | Reading degrees, rests and note values |
| H1 | Primary functions in major (T, S, D; cadences) |
| H2 | Diatonic triads in major |
| H3 | Four-part writing (soprano position, spacing) |
| H4 | Inversions (sixth chords, six-four chords) |
| H5 | The dominant seventh and its inversions |
| H6 | Minor keys |
| H7 | Parallel functions (Tp, Sp, Dp; deceptive cadence) |
| H8 | Secondary dominants and seventh chords |
| H9 | Neapolitan sixth and chromatic chords |

## Three ways to play the accompaniments

- [TonalPad](https://tonalhub.github.io/tonal-pad/): the `<1>` rows of `progressions/` and the "Pad line" of each `harmony/` file are what the pad writes. A number before a function is the top note (hold the number, then press the function).
- Keyboard: `keyboard/` writes both hands; the same patterns fit any progression in `progressions/`.
- Guitar: `guitar/` gives the patterns as TAB with chord symbols; the chord names in `progressions/` and `songs/` use the shapes of `g13-open-chord-chart.md`.

## Sources and license

The progressions and accompaniment patterns are common practice, written for this library. The songs are traditional or by composers and poets who died more than seventy years ago; each file names its source. No text or notation was copied from a modern edition.

The files are © 2026 the TonalScript project and licensed under [CC BY 4.0](../LICENSE-docs.md), like the grammar. The public-domain melodies and lyrics stay in the public domain; the license covers the arrangements, the exercises and their text. Suggested credit: *"TonalScript open library, CC BY 4.0, https://tonalscript.com"*.

## Four-part harmony (`harmony/`, 33 files)

Model progressions in four written voices on a piano grand staff, with the function row and a one-line pad version. One idea per file, ordered by curriculum unit.

| File | Title | Level | Unit |
| --- | --- | --- | --- |
| [`h1-authentic-cadence-third.md`](harmony/h1-authentic-cadence-third.md) | Authentic cadence · third on top | 1 | H1 |
| [`h1-authentic-cadence-octave.md`](harmony/h1-authentic-cadence-octave.md) | Authentic cadence · root on top | 1 | H1 |
| [`h1-authentic-cadence-fifth.md`](harmony/h1-authentic-cadence-fifth.md) | Authentic cadence · fifth on top | 1 | H1 |
| [`h1-plagal-cadence.md`](harmony/h1-plagal-cadence.md) | Plagal cadence | 1 | H1 |
| [`h1-half-cadence.md`](harmony/h1-half-cadence.md) | Half cadence | 1 | H1 |
| [`h1-tonic-dominant.md`](harmony/h1-tonic-dominant.md) | Tonic and dominant | 1 | H1 |
| [`h3-open-spacing.md`](harmony/h3-open-spacing.md) | Authentic cadence in open spacing | 2 | H3 |
| [`h3-soprano-3-2-1.md`](harmony/h3-soprano-3-2-1.md) | Soprano 3–2–1 | 2 | H3 |
| [`h4-tonic-sixth.md`](harmony/h4-tonic-sixth.md) | Tonic sixth chord | 2 | H4 |
| [`h4-passing-six-four.md`](harmony/h4-passing-six-four.md) | Passing six-four | 3 | H4 |
| [`h4-cadential-six-four.md`](harmony/h4-cadential-six-four.md) | Cadential six-four | 3 | H4 |
| [`h4-subdominant-sixth.md`](harmony/h4-subdominant-sixth.md) | Subdominant sixth chord | 2 | H4 |
| [`h5-dominant-seventh-incomplete.md`](harmony/h5-dominant-seventh-incomplete.md) | Dominant seventh · incomplete to complete | 3 | H5 |
| [`h5-dominant-seventh-complete.md`](harmony/h5-dominant-seventh-complete.md) | Dominant seventh · complete to incomplete | 3 | H5 |
| [`h5-six-five.md`](harmony/h5-six-five.md) | Dominant six-five | 3 | H5 |
| [`h5-four-three.md`](harmony/h5-four-three.md) | Dominant four-three | 3 | H5 |
| [`h5-four-two.md`](harmony/h5-four-two.md) | Dominant four-two | 3 | H5 |
| [`h5-shortened-dominant.md`](harmony/h5-shortened-dominant.md) | Shortened dominant | 3 | H5 |
| [`h6-minor-cadence.md`](harmony/h6-minor-cadence.md) | Minor cadence | 2 | H6 |
| [`h6-minor-dominant-seventh.md`](harmony/h6-minor-dominant-seventh.md) | Minor cadence with dominant seventh | 3 | H6 |
| [`h6-phrygian-half-cadence.md`](harmony/h6-phrygian-half-cadence.md) | Phrygian half cadence | 3 | H6 |
| [`h6-minor-cadential-six-four.md`](harmony/h6-minor-cadential-six-four.md) | Cadential six-four in minor | 3 | H6 |
| [`h7-deceptive-cadence.md`](harmony/h7-deceptive-cadence.md) | Deceptive cadence | 3 | H7 |
| [`h7-falling-thirds.md`](harmony/h7-falling-thirds.md) | Falling thirds | 2 | H7 |
| [`h7-supertonic-sixth.md`](harmony/h7-supertonic-sixth.md) | Supertonic sixth chord | 3 | H7 |
| [`h7-turnaround.md`](harmony/h7-turnaround.md) | T–Tp–Sp–D–T | 3 | H7 |
| [`h7-mediant-descending.md`](harmony/h7-mediant-descending.md) | Soprano 8–7–6–5 with Dp | 3 | H7 |
| [`h8-double-dominant.md`](harmony/h8-double-dominant.md) | Double dominant | 3 | H8 |
| [`h8-double-dominant-six-five.md`](harmony/h8-double-dominant-six-five.md) | Double dominant six-five | 4 | H8 |
| [`h8-dominant-of-sp.md`](harmony/h8-dominant-of-sp.md) | Dominant of Sp | 4 | H8 |
| [`h8-dominant-of-tp.md`](harmony/h8-dominant-of-tp.md) | Dominant of Tp | 4 | H8 |
| [`h8-dominant-of-s.md`](harmony/h8-dominant-of-s.md) | Dominant of S | 4 | H8 |
| [`h9-neapolitan-sixth.md`](harmony/h9-neapolitan-sixth.md) | Neapolitan sixth | 4 | H9 |

## Chord progressions (`progressions/`, 25 files)

Common progressions as function script: first the plain functions as pressed on TonalPad, then with a top line, a comping rhythm, bass and drums.

| File | Title | Level | Unit |
| --- | --- | --- | --- |
| [`p01-one-four-five.md`](progressions/p01-one-four-five.md) | I–IV–V–I | 1 | H1 |
| [`p02-fifties.md`](progressions/p02-fifties.md) | I–vi–IV–V (the 1950s progression) | 1 | H7 |
| [`p03-axis.md`](progressions/p03-axis.md) | I–V–vi–IV | 1 | H7 |
| [`p04-minor-start.md`](progressions/p04-minor-start.md) | vi–IV–I–V | 1 | H7 |
| [`p05-turnaround.md`](progressions/p05-turnaround.md) | I–vi–ii–V turnaround | 2 | H7 |
| [`p06-two-five-one.md`](progressions/p06-two-five-one.md) | ii–V–I with sevenths | 3 | H8 |
| [`p07-one-four-five-four.md`](progressions/p07-one-four-five-four.md) | I–IV–V–IV | 1 | H1 |
| [`p08-pachelbel.md`](progressions/p08-pachelbel.md) | Pachelbel progression | 2 | H7 |
| [`p09-twelve-bar-blues.md`](progressions/p09-twelve-bar-blues.md) | Twelve-bar blues | 2 | H5 |
| [`p10-mediant.md`](progressions/p10-mediant.md) | I–iii–IV–V | 2 | H7 |
| [`p11-circle-of-fifths.md`](progressions/p11-circle-of-fifths.md) | Diatonic circle of fifths | 3 | H7 |
| [`p12-flat-seven.md`](progressions/p12-flat-seven.md) | I–♭VII–IV–I | 2 | H8 |
| [`p13-secondary-dominant-to-tp.md`](progressions/p13-secondary-dominant-to-tp.md) | I–III–vi–IV | 2 | H8 |
| [`p14-minor-subdominant.md`](progressions/p14-minor-subdominant.md) | I–I7–IV–iv | 3 | H8 |
| [`p15-ragtime.md`](progressions/p15-ragtime.md) | I–VI7–II7–V7 | 3 | H8 |
| [`p16-jazz-turnaround.md`](progressions/p16-jazz-turnaround.md) | Imaj7–vi7–ii7–V7 | 3 | H8 |
| [`p17-royal-road.md`](progressions/p17-royal-road.md) | IV–V–iii–vi | 2 | H7 |
| [`p18-subdominant-pair.md`](progressions/p18-subdominant-pair.md) | I–IV–ii–V | 2 | H7 |
| [`p19-minor-cadence.md`](progressions/p19-minor-cadence.md) | i–iv–V–i | 1 | H6 |
| [`p20-andalusian.md`](progressions/p20-andalusian.md) | Andalusian cadence | 2 | H6 |
| [`p21-minor-pop.md`](progressions/p21-minor-pop.md) | i–♭VI–♭III–♭VII | 1 | H6 |
| [`p22-lament-bass.md`](progressions/p22-lament-bass.md) | Lament bass | 3 | H6 |
| [`p23-folia.md`](progressions/p23-folia.md) | La Folia | 3 | H6 |
| [`p24-romanesca.md`](progressions/p24-romanesca.md) | Romanesca | 3 | H6 |
| [`p25-neapolitan.md`](progressions/p25-neapolitan.md) | i–iv–N–V–i | 4 | H9 |

## Keyboard accompaniment (`keyboard/`, 20 files)

One accompaniment pattern per file, both hands written out over a short progression, with chord symbols and functions.

| File | Title | Level | Unit |
| --- | --- | --- | --- |
| [`k01-block-chords.md`](keyboard/k01-block-chords.md) | Block chords | 1 | H1 |
| [`k02-half-note-chords.md`](keyboard/k02-half-note-chords.md) | Half-note chords with root and fifth | 1 | H1 |
| [`k03-stride-bass-chord.md`](keyboard/k03-stride-bass-chord.md) | Bass–chord (stride) left hand | 2 | H1 |
| [`k04-alberti-bass.md`](keyboard/k04-alberti-bass.md) | Alberti bass | 2 | H1 |
| [`k05-broken-chord-ballad.md`](keyboard/k05-broken-chord-ballad.md) | Ballad broken chords with the ninth | 2 | H1 |
| [`k06-right-hand-arpeggio.md`](keyboard/k06-right-hand-arpeggio.md) | Right-hand arpeggio | 2 | H1 |
| [`k07-pop-eighths.md`](keyboard/k07-pop-eighths.md) | Pop eighth-note chords | 2 | H1 |
| [`k08-three-three-two.md`](keyboard/k08-three-three-two.md) | Syncopated 3+3+2 | 3 | H1 |
| [`k09-rock-quarters.md`](keyboard/k09-rock-quarters.md) | Rock: quarter-note chords over driving eighths | 2 | H1 |
| [`k10-offbeat-reggae.md`](keyboard/k10-offbeat-reggae.md) | Off-beat chords (reggae, ska) | 3 | H1 |
| [`k11-waltz.md`](keyboard/k11-waltz.md) | Waltz: bass–chord–chord | 1 | H1 |
| [`k12-six-eight-arpeggio.md`](keyboard/k12-six-eight-arpeggio.md) | Six-eight arpeggio | 2 | H1 |
| [`k13-twelve-eight-triplets.md`](keyboard/k13-twelve-eight-triplets.md) | Twelve-eight ballad triplets | 2 | H1 |
| [`k14-habanera-bass.md`](keyboard/k14-habanera-bass.md) | Habanera (tango) bass | 3 | H6 |
| [`k15-swing-comping-walking-bass.md`](keyboard/k15-swing-comping-walking-bass.md) | Swing comping over a walking bass | 4 | H8 |
| [`k16-bossa-nova.md`](keyboard/k16-bossa-nova.md) | Bossa nova | 4 | H8 |
| [`k17-boogie-woogie-blues.md`](keyboard/k17-boogie-woogie-blues.md) | Boogie-woogie twelve-bar blues | 3 | H5 |
| [`k18-shell-voicings.md`](keyboard/k18-shell-voicings.md) | Left-hand shell voicings | 4 | H8 |
| [`k19-diatonic-triads-major.md`](keyboard/k19-diatonic-triads-major.md) | Diatonic triads in major | 1 | H2 |
| [`k20-diatonic-triads-minor.md`](keyboard/k20-diatonic-triads-minor.md) | Diatonic triads in minor | 1 | H2 |

## Guitar accompaniment (`guitar/`, 14 files)

Strumming and picking patterns as TAB with chord symbols, plus two chord charts.

| File | Title | Level | Unit |
| --- | --- | --- | --- |
| [`g01-whole-note-strums.md`](guitar/g01-whole-note-strums.md) | Open chords in whole notes | 1 | H1 |
| [`g02-quarter-note-strums.md`](guitar/g02-quarter-note-strums.md) | Four down-strokes | 1 | H1 |
| [`g03-down-down-up-up-down-up.md`](guitar/g03-down-down-up-up-down-up.md) | Strumming: down, down-up, up-down-up | 2 | H1 |
| [`g04-bass-strum.md`](guitar/g04-bass-strum.md) | Bass–strum with alternating bass | 2 | H1 |
| [`g05-waltz-bass-strum-strum.md`](guitar/g05-waltz-bass-strum-strum.md) | Waltz: bass–strum–strum | 1 | H1 |
| [`g06-arpeggio-eighths.md`](guitar/g06-arpeggio-eighths.md) | Finger-picked arpeggio p-i-m-a-m-i-m-i | 2 | H1 |
| [`g07-travis-picking.md`](guitar/g07-travis-picking.md) | Alternating-thumb (Travis) picking | 3 | H1 |
| [`g08-six-eight-arpeggio.md`](guitar/g08-six-eight-arpeggio.md) | Six-eight arpeggio in A minor | 2 | H6 |
| [`g09-power-chords.md`](guitar/g09-power-chords.md) | Power chords in eighth notes | 2 | H1 |
| [`g10-blues-shuffle.md`](guitar/g10-blues-shuffle.md) | Twelve-bar blues shuffle in A | 3 | H5 |
| [`g11-offbeat-chops.md`](guitar/g11-offbeat-chops.md) | Off-beat chops (reggae, ska) | 3 | H1 |
| [`g12-bossa-nova.md`](guitar/g12-bossa-nova.md) | Bossa nova comping | 4 | H8 |
| [`g13-open-chord-chart.md`](guitar/g13-open-chord-chart.md) | Open chord chart | 1 | H2 |
| [`g14-barre-chord-chart.md`](guitar/g14-barre-chord-chart.md) | Movable barre chords | 3 | H2 |

## Drum grooves (`drums/`, 16 files)

Four-bar grooves with a fill, as drum rows that TonalPad's drum pad also writes.

| File | Title | Level | Unit |
| --- | --- | --- | --- |
| [`d01-rock-eighths.md`](drums/d01-rock-eighths.md) | Rock beat in eighth notes | 1 | R1 |
| [`d02-rock-syncopated-kick.md`](drums/d02-rock-syncopated-kick.md) | Rock beat with a syncopated kick | 2 | R1 |
| [`d03-sixteenth-note-hats.md`](drums/d03-sixteenth-note-hats.md) | Sixteenth-note hi-hat | 2 | R1 |
| [`d04-four-on-the-floor.md`](drums/d04-four-on-the-floor.md) | Four on the floor | 1 | R1 |
| [`d05-shuffle.md`](drums/d05-shuffle.md) | Shuffle | 2 | R1 |
| [`d06-jazz-swing-ride.md`](drums/d06-jazz-swing-ride.md) | Jazz swing on the ride | 3 | R1 |
| [`d07-bossa-nova.md`](drums/d07-bossa-nova.md) | Bossa nova | 3 | R1 |
| [`d08-six-eight-ballad.md`](drums/d08-six-eight-ballad.md) | Six-eight ballad | 1 | R1 |
| [`d09-waltz.md`](drums/d09-waltz.md) | Waltz | 1 | R1 |
| [`d10-reggae-one-drop.md`](drums/d10-reggae-one-drop.md) | Reggae one drop | 3 | R1 |
| [`d11-funk-ghost-notes.md`](drums/d11-funk-ghost-notes.md) | Funk with ghost notes | 4 | R1 |
| [`d12-half-time.md`](drums/d12-half-time.md) | Half-time feel | 2 | R1 |
| [`d13-train-beat.md`](drums/d13-train-beat.md) | Train beat | 3 | R1 |
| [`d14-slow-blues-twelve-eight.md`](drums/d14-slow-blues-twelve-eight.md) | Slow blues in 12/8 | 2 | R1 |
| [`d15-boom-bap.md`](drums/d15-boom-bap.md) | Boom bap | 3 | R1 |
| [`d16-one-bar-fills.md`](drums/d16-one-bar-fills.md) | One-bar fills | 2 | R1 |

## Songs with accompaniment (`songs/`, 9 files)

Public-domain melodies as lead sheets with a written guitar or piano accompaniment.

| File | Title | Level | Unit |
| --- | --- | --- | --- |
| [`s01-amazing-grace.md`](songs/s01-amazing-grace.md) | Amazing Grace | 2 | H1 |
| [`s02-auld-lang-syne.md`](songs/s02-auld-lang-syne.md) | Auld Lang Syne | 2 | H5 |
| [`s03-greensleeves.md`](songs/s03-greensleeves.md) | Greensleeves | 3 | H6 |
| [`s04-silent-night.md`](songs/s04-silent-night.md) | Silent Night | 2 | H1 |
| [`s05-arirang.md`](songs/s05-arirang.md) | Arirang | 2 | H7 |
| [`s06-oh-susanna.md`](songs/s06-oh-susanna.md) | Oh! Susanna | 1 | H1 |
| [`s07-happy-birthday.md`](songs/s07-happy-birthday.md) | Happy Birthday to You | 1 | H1 |
| [`s08-jingle-bells.md`](songs/s08-jingle-bells.md) | Jingle Bells (chorus) | 2 | H8 |
| [`s09-brahms-lullaby.md`](songs/s09-brahms-lullaby.md) | Wiegenlied (Lullaby) | 2 | H5 |
