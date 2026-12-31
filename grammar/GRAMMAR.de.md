# TonalScript-Grammatik

[Englisches Original](GRAMMAR.md)

Mit TonalScript schreibst du Musik als Klartext: Melodie, Rhythmus, Harmonie, Liedtext, Akkordsymbole, Gitarrentabulatur und Schlagzeug. Eine TonalScript-Datei lässt sich in jedem Texteditor lesen und von Hand oder mit einem KI-Assistenten schreiben. Der [TonalScript-Editor](https://app.tonalscript.com/?lang=de) öffnet sie als Noten und als Klang.

Dies ist die aktuelle Grammatik, Stand TonalScript 0.25.19 (Dezember 2026), und die einzige: Eine Schreibweise, die hier nicht beschrieben ist, gehört nicht zu TonalScript. Alle vollständigen Beispiele in einem `tonalscript`-Block wurden mit der TonalScript-Engine geprüft.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Inhalt: [Dokument](#1-document) · [Tonhöhe](#2-pitch) · [Rhythmus](#3-rhythm) · [Akkorde und Harmonie](#4-chords-and-harmony) · [Systeme](#5-staves-and-layers) · [Liedtext, Akkordsymbole und Notentext](#6-lyrics-chord-charts-and-score-text) · [Form](#7-form-and-repeats) · [Oktavzeichen](#8-octave-signs) · [Ausdruck](#9-articulation-and-expression) · [Schlagzeug](#10-drums-and-percussion) · [Gitarrentabulatur](#11-guitar-tab) · [Optionen](#12-document-options) · [Anzeige](#13-typed-and-displayed-forms) · [Ein korrektes Skript schreiben](#14-writing-a-correct-script)

<a id="1-document"></a>

## 1. Dokument

Ein Dokument besteht aus Zeilen. Tags stehen in spitzen Klammern: `<tempo=84>`, `<s>`, `<ly>`.

| Zeile | Bedeutung |
| --- | --- |
| `# Title` | Titel. `## Subtitle` (Untertitel), `### Composer` (Komponist), `#### Lyricist` (Textdichter), `##### Arranger` (Bearbeiter) und `###### Copyright` funktionieren genauso: Schreibe nur den Namen, eine Ebene pro Zeile. Je Ebene zählt die erste Zeile. |
| `<tempo=84> <4/4> <1=C>` | Einstellungen: Tempo in Vierteln, Taktart und Tonart. |
| `<m1>` | Beginnt Takt 1 und eine neue Akkolade. `<m2>`, `<m3>` … beginnen spätere Takte. |
| `<s> 1 2 3 5 \|` | Eine Musikzeile: erst das Systemtag, dann die Noten. |
| jede andere Textzeile | Klartext. Er wird nie gespielt und erscheint nicht in den Noten. |

Eine Notenzeile ohne Tag setzt das System der Zeile direkt darüber fort. Nach einer Leerzeile oder einer Textzeile ist sie Klartext, ebenso Noten hinter einem Tag, das allein steht, etwa `<drum>`. Eine solche Zeile wird nicht gespielt, und der Editor nennt sie in einem Hinweis. Beginne jede Musikzeile mit ihrem Systemtag und setze keine Noten in einen Textabsatz.

### Einstellungen

- **Tempo** `<tempo=84>`: Viertel pro Minute, 30–240. Tempowörter dürfen vor der Zahl oder allein stehen: `<tempo=Allegro 120>` druckt fett *Allegro* mit ♩ = 120, `<tempo=Andante mosso>` druckt die Wörter und behält das laufende Tempo bei (60 am Stückanfang). Die Wörter beginnen mit einem Buchstaben. Eine Zahl am Ende gilt immer als Tempo, schreibe also „Tempo I“ und nicht „Tempo 1“.
- **Taktart** `<3/4>`, `<6/8>`: Zähler 1–16, Nenner 2, 4, 8 oder 16. `<4/4=C>` druckt den Viervierteltakt als C-Zeichen, `<2/2=C/>` den Alla-breve-Takt als ¢. Das Zeichen ändert nur das Notenbild.
- **Tonart** `<1=C>`, `<1=F#>`, `<1=Bb>`. Molltonarten enden auf `m`: `<1=Am>`, `<1=C#m>`.

Eine Einstellung hinter einem Takttag gilt ab diesem Takt für alle Systeme: `<m5><tempo=90><3/4><1=G>`. Steht davor eine Leerzeile und direkt darunter eine Systemzeile, beginnt dort zugleich der Abschnitt mit diesem Takt, wie bei einer einzelnen `<m5>`-Zeile: Eine Stimme oder Liedtextzeile, die dort zum ersten Mal vorkommt, etwa `<s.2>`, beginnt in Takt 5. Zwischen den Zeilen eines Abschnitts ändert die Zeile nur die Einstellung.

### Auftakt

`<m0>` ist ein Auftakt mit seiner tatsächlichen Länge. Darauf folgt `<m1>`. Eine Schlagzeugzeile beginnt bei `<m1>`. Sie darf den Auftakt als gleich lange Pause schreiben, zum Beispiel `<d> 0_ | x x x x |`. Schläge im Auftakt werden nicht unterstützt.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Seitenumbrüche

`<page>` beginnt eine neue Seite mit dem ersten Takt, der danach geschrieben ist. Setze das Tag auf eine eigene Zeile über das `<mN>` des Takts oder innerhalb einer Zeile vor den Takt. Es ordnet nur die Seite in der Paper View, im Druck und im PDF an: Noten, Zeitverlauf, Taktzahlen und Wiedergabe bleiben gleich. Mit einer neuen Seite beginnt immer auch eine neue Akkolade. Ein `<page>` vor dem ersten oder nach dem letzten Takt bewirkt nichts.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Mehrere Stücke in einem Skript

Eine Zeile `# Title` unterhalb von Musik beginnt ein weiteres Stück, wenn dessen Musik neu ansetzt: Die Zeilen unter dem Titel legen Taktart, Tempo oder Tonart fest, oder ein System, das schon Musik enthält, wird ohne Taktnummer oder ab einer früheren Taktnummer erneut geschrieben.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

Das obere Stück endet mit einem Schlussstrich. Das neue Stück beginnt in einer neuen Akkolade mit seinen eigenen Angaben von `#` bis `#####` und zeigt Tonart, Taktart und Tempo neu an. Die Copyright-Zeile mit `######` gilt für das ganze Skript. Für eine neue Seite schreibst du `<page>` über den Titel. Ein `<mN>` bezeichnet einen Takt des ganzen Skripts, die Nummern zählen also weiter: Der Editor schreibt `<mN>` unter den späteren Titel und nummeriert dieses Stück neu, wenn die Musik darüber länger oder kürzer wird. In den gedruckten Noten zählt jedes Stück wieder ab 1. Tonart, Taktart und Tempo gelten weiter, bis das neue Stück eigene Angaben macht. Wiederholungen, D.C. und D.S. sowie Dynamik reichen nie in ein anderes Stück. Alle Stücke teilen sich die Systeme des Skripts.

Eine Zeile mit `# ` ist immer ein Name und nie eine Anmerkung. Schreibe Anmerkungen als einfache Textzeilen ohne `#`.

<a id="2-pitch"></a>

## 2. Tonhöhe

### Zahlen: Stufen der Tonart

`1`–`7` sind die Stufen der Durtonleiter auf dem Grundton der Tonart, `0` ist eine Pause. In C ist `1` das C4 (eingestrichenes C).

| Eingabe | Bedeutung |
| --- | --- |
| `1 2 3 4 5 6 7` | In C: C D E F G A H (international B) |
| `19` / `18` | Eine Oktave höher / tiefer. `199` liegt zwei Oktaven höher. Jedes weitere Zeichen versetzt um eine weitere Oktave: `1888` liegt drei Oktaven tiefer. Entgegengesetzte Zeichen heben sich auf: `198` = `1`. |
| `4#` / `7b` | Einen Halbton höher / tiefer. `##` und `bb` sind zulässig. |
| `0` | Pause |

Dieselbe Zahl bezeichnet überall dieselbe Tonhöhe: in einer Melodie, als oberster Ton eines Akkords oder als sein Bass.

**Molltonarten werden wörtlich notiert.** Die Zahlen bleiben Stufen der gleichnamigen Durtonart. Die natürliche Molltonleiter schreibst du also `1 2 3b 4 5 6b 7b`. In a-Moll ist `3` ohne Vorzeichen C♯ und `3b` C. Nichts wird automatisch erniedrigt.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Buchstaben: Tonnamen

Der Editor kann dieselbe Musik auch mit Tonnamen statt Zahlen anzeigen und bearbeiten (Ansicht **cde**). Kleine Buchstaben gibst du nach deutscher Schreibweise ein, `c d e f g a h`: `h` ist der Ton H (international B) und `hb` der Ton B (B♭). Akkordsymbole mit Großbuchstaben bleiben international: `[B]` ist H-Dur und `[Bb]` B-Dur. Buchstaben ohne Vorzeichen folgen der Tonart: In A-Dur ergibt `a h c d e f g` die Töne A H C♯ D E F♯ G♯. Schreibe `♮` für ein Auflösungszeichen, `#` und `b` für ein absolutes Kreuz oder Be. Die Oktavzeichen `9`/`8` und alle Rhythmuszeichen funktionieren wie bei Zahlen.

Gespeichert wird eine TonalScript-Datei immer mit Zahlen. Der Editor übersetzt zwischen beiden Ansichten, und das Umschalten ändert die Musik nie. Wähle am Bildschirm, was du leichter liest, aber schreibe Dateien und KI-Antworten mit Zahlen: Eine Klartextdatei mit Buchstaben spielt nicht (ein einzelnes `d` würde sogar als Akkord d gelesen). Bünde als Buchstaben in der Tabulatur wie `{-dcaba}` sind die Ausnahme und werden auch in einer Datei so gelesen.

<a id="3-rhythm"></a>

## 3. Rhythmus

Eine Note ohne Zeichen ist eine Viertelnote. Die Zeichen folgen auf die Tonhöhe.

| Eingabe | Bedeutung |
| --- | --- |
| `1` | Viertelnote |
| `1_` `1__` `1___` | Achtel, Sechzehntel, Zweiunddreißigstel. Jedes `_` halbiert den Wert. |
| `1'` | Punktiert: `1'` ist eine punktierte Viertel, `1_'` eine punktierte Achtel. |
| `1-` `1--` `1---` | Jedes `-` fügt eine Viertel hinzu: Halbe, punktierte Halbe, Ganze. |
| `1_ 1_~` | Haltebogen: `~` steht an der zweiten Note, die dieselbe Tonhöhe wiederholt. |
| `(1_2_3_)` | Triole: drei gleich lange Noten in der Zeit von zwei. |
| `(!1_2_3_)` | Dieselbe Triole, ohne Klammer und Zahl gedruckt. `!` gilt für alle Triolen und anderen N-tolen. |
| `0` `0_` `0-` | Pausen erhalten dieselben Zeichen. |
| `\|` | Taktstrich. `\|\|` ist ein Doppelstrich. |

Zusammengeschriebene kurze Noten erhalten einen gemeinsamen Balken: `1_2_3_4_`. Ein Leerzeichen beginnt eine neue Balkengruppe: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Akkorde und Harmonie

### Gleichzeitige Töne

Töne in eckigen Klammern erklingen zusammen, geschrieben von oben nach unten oder in beliebiger Reihenfolge: `[531]` ergibt in C die Töne G E C. Rhythmuszeichen stehen hinter der Klammer: `[531]-` ist eine Halbe.

### Akkordsymbole im System

Ein Großbuchstabe nach `[` ist ein klingendes Akkordsymbol: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Verwende internationale Grundtöne (B ist der Ton H, Bb der Ton B). Kleinbuchstaben in Klammern sind nur in der cde-Ansicht des Editors einzelne Töne. In einer Datei schreibst du sie als Zahlen (`[531]`). Einen Durakkord mit hinzugefügter Sexte schreibst du als Mollseptakkord der Parallele über demselben Bass: `[Am7/C]`, nicht `[C6]`. Gängige Schreibweisen wie `CM7`, `C^7`, `Cmin7`, `Cø7` und `C°7` sind zulässig.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Harmonische Funktionen

Eine Funktion benennt einen Akkord nach seiner Rolle in der Tonart. Großbuchstaben stehen für Dur, Kleinbuchstaben für Moll. Die Buchstaben folgen der deutschen Funktionstheorie.

| Eingabe | In C-Dur |
| --- | --- |
| `T` `S` `D` | Tonika C, Subdominante F, Dominante G (Dur) |
| `t` `s` `d` | c-Moll, f-Moll, g-Moll |
| `DD` / `SS` | Doppeldominante (D-Dur) / Doppelsubdominante (B♭-Dur) |
| `Tp` `Sp` `Dp` | Parallelklänge in Moll (Mollparallelen): a-Moll, d-Moll, e-Moll |
| `TP` | A-Dur |
| `Tg` `Dg` | Gegenklänge: e-Moll, h-Moll |
| `N` / `n` | Einen Halbton höher: Des-Dur (D♭) / des-Moll |
| `Dv` | Vermindert: H D F |
| `Dvv` | Verminderter Septakkord: H D F A♭. `DV` ist derselbe Akkord. |

So verändert jeder Buchstabe nach dem ersten den Akkord:

| Buchstabe | Von einem Durakkord aus | Von einem Mollakkord aus |
| --- | --- | --- |
| `p` / `P` | Grundton eine kleine Terz tiefer | Grundton eine kleine Terz höher |
| `g` / `G` | Grundton eine große Terz höher | Grundton eine große Terz tiefer |
| `N` / `n` | Grundton einen Halbton höher | Grundton einen Halbton höher |
| `v` | Grundton eine große Terz höher, vermindert | gleicher Grundton, vermindert |
| `v` nach `v` | fügt die verminderte Septime hinzu | |

Ein großer Beziehungsbuchstabe ergibt einen Durakkord, ein kleiner einen Mollakkord. Regeln:

- Eine Funktionsbezeichnung hat höchstens drei Buchstaben, `v` nicht mitgezählt.
- Nur `DD` und `SS` wiederholen einen Buchstaben. Jedes weitere `T`, `S` oder `D` beginnt einen neuen Akkord: `TSD` sind drei Akkorde, `T S D`.
- Beziehungsbuchstaben werden nicht wiederholt: `Tpp` ist kein Akkord.
- Der Rhythmus steht hinter der Funktion: `T_` ist ein Akkord als Achtel, `T_S_D_` sind drei Akkorde in Achteln.

**Akkordfarbe und Septimen** stehen hinter der Funktionsbezeichnung:

| Eingabe | Akkord über C |
| --- | --- |
| `T'` / `T"` | Septakkord C E G B♭ (C7) / großer Septakkord C E G H (Cmaj7) |
| `T~` | Quartvorhalt C F G (sus4) |
| `T9` | Sekundvorhalt C D G (sus2) |
| `T99` | Übermäßig C E G♯ |
| `T8` / `T88` | Drop-2-Lage / Drop-3-Lage |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Sopran, Funktion, Bass (SFB)

Eine Zahl vor der Funktion ist der **oberste Ton**, der Akkord wird darunter aufgebaut. Eine Zahl nach der Funktion ist der **Bass**. Statt den Bass auszuschreiben, kannst du mit einem Basszeichen am Ende eine Umkehrung wählen.

| Eingabe | Ergebnis in C |
| --- | --- |
| `5T` | C-Dur mit G oben: G E C |
| `19T` | C5 oben: C5 G4 E4 |
| `5T1.` | G oben, C4 als geschriebener Bass |
| `19T18.` | C5 G4 E4 über C3 |
| `T.` `T,` `T:` `T;` | Grundton, Terz, Quinte, Septime im Bass |
| `T/` `T\` | Sekunde, Quarte im Bass |

Ein Basszeichen setzt seinen Basston in die nächste Lage unter dem Akkord. Ein Akkord hat höchstens vier klingende Töne.

Ein oberster Ton außerhalb des einfachen Dreiklangs ergänzt diesen: `4T` ist ein Quartvorhalt (C F G), `7T` fügt die große Septime hinzu, `6T` spielt den Akkord auf der 6. Stufe (a-Moll, geschrieben `6Tp`), und `2T` behält die Terz und fügt die None hinzu (C E G D). Ausdrücklich gesetzte Zeichen haben Vorrang: `2T9` ist ein Sekundvorhalt.

Die Harmonie dauert so lange wie der erste oberste Ton, sonst wie der erste Basston, sonst gilt der eigene Rhythmus der Funktion (ohne Angabe eine Viertel).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Systeme und Stimmen

| Tag | System |
| --- | --- |
| `<1>` `<2>` `<3>` | Allgemeine Systeme im Violinschlüssel, nach Nummern geordnet |
| `<s>` `<a>` `<t>` `<b>` | Sopran, Alt, Tenor (nach unten oktavierter Violinschlüssel), Bass |
| `<p>`, dann `<rh>` und `<lh>` | Klavier mit rechter und linker Hand in einer Akkolade |
| `<g>` | Gitarrensystem mit Tabulatur |
| `<d>` / `<r>` | Schlagzeug / einzeiliges Perkussionssystem |

Eine Zahl hinter dem Buchstaben bezeichnet ein weiteres System derselben Art (`<s2>`, `<rh2>`). Ein Punkt fügt im selben System eine unabhängige Stimme hinzu: `<s.2>`, `<rh.2>`. Instrumententags auf einer eigenen Zeile wählen den Klang: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` und andere. In einem `<g>`-System bestimmt das Instrument auch Namen, Schlüssel, Stimmung und Art der Tabulatur: `<g> <lute>` zeigt französische Buchstaben, `<g> <theorbo>` italienische Ziffern, und ein Melodieinstrument wie `<g> <cello>` hat keine Tabulatur.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Zwei Hände

Die beiden Hände eines Tasteninstruments (`<rh>` und `<lh>`) bilden von selbst ein Paar. Das gilt für jedes zweihändig gespielte Instrument: Klavier, E-Piano, Orgel, Cembalo und die übrigen. Schreibe in einer Hand Noten und in der anderen bloße Funktionen. Eine bloße Funktion hat weder einen geschriebenen obersten Ton noch einen geschriebenen Bass.

Eine Funktion in der linken Hand steht unter dem Ton der rechten Hand. Die linke Hand spielt einen Akkord, den eine Hand greifen kann: den Bass in der Basslage (etwa E2–D3) und zwei Mittelstimmen eng darüber, alle unter dem Ton der rechten Hand.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Hier spielt die linke Hand G2 D3 G3 unter H4, C3 E3 G3 unter A4, D3 F♯3 A3 unter G4 und G2 D3 H3 unter F♯4. Das F♯4 ist ein Durchgangston: Der Akkord bleibt eine einfache Tonika.

Eine Funktion in der rechten Hand steht über dem Ton der linken Hand. Dieser Basston bestimmt die Umkehrung (Grundton, Terz, Quinte oder Septime; bei jedem anderen Ton bleibt es bei der Grundstellung), die rechte Hand spielt drei Oberstimmen in enger Lage ab F3 aufwärts, und die linke Hand allein spielt den Bass.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Hier steht das zweite `T` über E3 und wird zu `T,`. Ein `D` über der Septime (F unter G) ergibt V⁴₂.

- Unter einem obersten Ton steht eine Funktion ohne Basszeichen in Grundstellung. Ein Basszeichen oder eine geschriebene Basszahl bestimmt weiterhin den Bass. Ein oberster Ton, der kein Akkordton ist (ein Durchgangston), legt nur die Lage fest.
- Wo die andere Hand pausiert, bleibt der Akkord tief und spielt alle Akkordtöne selbst.
- Stimmen bilden Paare nach ihrer Nummer (`<rh.2>` mit `<lh.2>`). Hat die andere Hand keine Stimme mit dieser Nummer, gilt ihre erste Stimme. Schreiben beide Hände Funktionen, entsteht kein Paar.
- Geschriebene oberste Töne, geschriebene Basstöne, Basszeichen und Akkorde in Klammern bleiben genau wie geschrieben.

Die automatische Stimmführung (`<voicing=full>`) wählt weiterhin unter den möglichen Lagen über einem Bass. Zusammen mit `<doubling=omit>` wiederholen die Oberstimmen die Tonklasse des Basstons nicht und bewegen sich daher nie in Oktaven mit dem Bass: Ein Dreiklang behält seine beiden übrigen Töne (über dem Grundton Terz und Quinte). `<fifth=omit>` lässt die Quinte dann nur weg, wenn zwei Oberstimmen übrig bleiben, wie im Septakkord (Terz und Septime).

Für Akkordbezeichnungen gilt überall dieselbe Regel: Liegt im Bass eines anderen Systems die Septime eines geschriebenen Akkords, liest die Analyse den Septakkord. Das gilt auch, wenn die automatische Stimmführung die Quinte des Akkords weglässt.

### Andere Systeme: `bass=` und `top=`

Systeme, die nicht die beiden Hände eines Instruments sind, bilden nie von selbst Paare: Chorstimmen, nummerierte Systeme, Gitarrenstimmen. Nenne dort im Tag die Stimme, der die Funktionen folgen sollen. `bass=` setzt jede bloße Funktion über den Ton, der in der genannten Stimme klingt, so wie eine rechte Hand über der linken steht. `top=` setzt sie unter den Ton, der in der genannten Stimme klingt, so wie eine linke Hand unter der rechten steht.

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

Schreibe das Attribut einmal, spätere Zeilen dieser Stimme verwenden das einfache Tag. Eine Stimme erhält entweder `bass=` oder `top=`. Zwischen zwei Händen ist das Attribut nur für eine andere als die automatische Paarung nötig.

Jedes System hat seinen eigenen Zeitverlauf. Takttags richten die Systeme aneinander aus: Schreibe `<m2>` vor den zweiten Takt jedes Systems oder setze eine eigene Zeile mit `<m2>` vor die Systeme dieser Akkolade.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Liedtext, Akkordsymbole und Notentext

Datenzeilen folgen auf das System, zu dem sie gehören. Eine Angabe nach `:` nennt das System ausdrücklich.

| Zeile | Bedeutung |
| --- | --- |
| `<ly> …` | Liedtext, eine Silbe pro Note. `<ly:s>` gehört zum Sopran, `<ly2:s>` ist die zweite Strophe. `<ly^:s>` druckt die Zeile über das System. |
| `<ch> …` | Akkordsymbole über dem System. Stumm. |
| `<fn> …` | Funktionen als römische Stufen unter dem untersten System. Stumm. |
| `<tx> … </tx>` | Text in den Noten, auf einer Zeile. |
| `<pd> …` | Haltepedal (Klavier) oder Weiterklingen (Gitarre), ein Zeichen pro Note. Stumme Daten. |
| `<tb:g1> …` | Gitarrentabulatur für System `g1` (Abschnitt 11). |

**Liedtext.** Trenne Silben mit Leerzeichen und übernimm die Taktstriche der Musik. Ein Bindestrich am Ende verbindet die Silben eines Wortes (`Morn- ing`), `_` verlängert die vorige Silbe über die nächste Note, und `*` überspringt eine Note. Ein `^` hinter der Strophe (`<ly^:s>`, `<ly2^:s.2>`) druckt diese Zeile über das System, etwa für ein Solo, das sich ein System mit dem Chor teilt.

**Weitere Strophen.** `<ly2:s>` unter `<ly:s>` ist die zweite Strophe, `<ly3:s>` die dritte. Noten mit mehr als einer Strophe wiederholen sich von selbst (Abschnitt 7). `<lyric-repeat=off>` in der Einstellungszeile schaltet das ab: Alle Strophen werden weiterhin gedruckt, und geschriebene Wiederholungen behalten ihre Anzahl.

**Akkordsymbole.** Stehen in einem Takt nur Akkorde, teilen sie ihn gleichmäßig: In 4/4 setzt `[C] [G]` das G auf Schlag 3. Steht im Takt ein Haltezeichen, eine Pause oder ein Rhythmuszeichen, gelten Notenwerte: Ein Akkord ohne Zeichen dauert eine Viertel, jedes `-` hält ihn eine Viertel länger, und `0` ist eine Viertelpause. `[C] - - [G]` setzt das G also auf Schlag 4. `·` blendet einen Akkord auf seinem Schlag aus. Eine `<ch>`-Zeile ist nur Beschriftung. Damit Akkorde klingen, schreibe sie in ein System.

**Taktstriche in Zusatzzeilen.** Liedtext-, Akkord-, Funktions- und Pedalzeilen übernehmen die Taktstriche ihrer Musik. `|`, `||`, `|]`, `|:`, `:|`, `:|*3`, `|>` und `>|` zählen dort je als ein Taktstrich, im Liedtext auch direkt an einem Wort. Nur die Musikzeile legt Wiederholungen und Klammern fest. Soll der Strich im Wort gedruckt werden, setze das Wort in Anführungszeichen: `"a|b"`. Ein leerer Takt in einer Liedtextzeile überspringt keine Noten: Schreibe `*` für jede Note ohne Silbe.

**Funktionen als Beschriftung.** `<fn> T | D' T |` ergibt in C die Stufen I, V⁷, I. In einer `<fn>`-Zeile bedeutet `D` die Dominante, in einer `<ch>`-Zeile ist `D` der D-Dur-Akkord. Für eine `<fn>`-Zeile gilt derselbe Rhythmus wie für eine Akkordzeile: `<fn> T - - D |` setzt I auf Schlag 1 und V auf Schlag 4, und `T_` oder `D__` verkürzt eine Funktion wie im System. Klammern in einer `<fn>`-Zeile sind wörtliche Akkordsymbole. Schreibe Funktionen ohne Klammern.

**Notentext.** `<tx> rit. </tx>` auf einer eigenen Zeile steht am ersten Takt der Musikzeile darüber, `<tx> <m5> a tempo </tx>` nennt den Takt. Innerhalb einer Musikzeile steht der Text auf dem jeweiligen Schlag. Besetzungsangaben wie „Tutti“, „Solo“, „S solo“ oder „Chor“ werden fett gedruckt, Vortragsanweisungen wie „cresc.“, „dim.“, „rit.“, „poco a poco cresc.“ oder „(cresc.)“ kursiv.

**Pedal.** Eine `<pd>`-Zeile enthält ein Zeichen pro Anschlag: `P` tritt das Haltepedal bei dieser Note (noch einmal geschrieben, während es getreten ist, wechselt es das Pedal), `*` löst es nach dieser Note, und `-` lässt es, wie es ist. `|` darf Takte trennen. Am Klavier teilen sich beide Hände das Pedal, gedruckt wird es als Ped. mit Klammer. In einem Gitarrensystem lässt dieselbe Zeile die Töne weiterklingen. Wiedergabe, MIDI-Export und MIDI-Ausgabe folgen ihr (CC64). Die Noten ändert sie nie. Bei Orgel, Cembalo und anderen Tasteninstrumenten ohne Haltepedal bleibt die Zeile erhalten, ist aber unsichtbar und stumm.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Mehrzeilige Zeilen.** Eine Liedtext-, Akkord- oder Pedalzeile, die mit ihrem eigenen Tag und einem Schrägstrich geschlossen wird, darf über mehrere Zeilen laufen und gilt als eine Zeile: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Systemtags werden nie geschlossen. Eine Tabulaturzeile läuft ohne schließendes Tag weiter: Eine Zeile ohne Tag direkt darunter, die mit einem Griff beginnt, setzt sie fort (Abschnitt 11).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Form und Wiederholungen

| Eingabe | Bedeutung |
| --- | --- |
| `\|: … :\|` | Einmal wiederholen (zwei Durchgänge) |
| `:\|*3` | Insgesamt drei Durchgänge (2–16) |
| `\|>` … `:\|` | Erste Klammer. Die zweite Klammer folgt auf das Wiederholungszeichen. `>\|` beendet eine längere zweite Klammer, `>\|\|` mit geschlossener Klammer. |
| `%` | Vorigen Takt wiederholen, allein in seinem Takt; auch in Schlagzeugzeilen |
| `\|\|` | Doppelstrich |
| `\|]` | Schlussstrich |
| `<m8><d.c. al fine>` | Sprünge an einem Takt: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Abschnitt A ab Takt 1. `@[>ABBA]` legt die Spielreihenfolge fest. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Wiederholung für Strophen.** In jeder Stimme eines Liedes reicht die automatische Wiederholung vom ersten bis zum letzten Takt, in dem eine Note zwei oder mehr Strophen trägt, samt allen Takten dazwischen. Überlappen sich solche Abschnitte in verschiedenen Stimmen, teilen sie sich eine Wiederholung. Die größte Zahl von Strophen auf einer einzelnen Note bestimmt die Zahl der Durchgänge, höchstens 16. Eine geschriebene Wiederholung hat Vorrang, wo sie sich mit einem anderen Taktbereich überschneidet. Bei gleichem Bereich gilt die höhere Zahl, nur bei erster und zweiter Klammer bleibt die geschriebene Zahl. Hier erklingt die Musik zweimal, einmal je Strophe:

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

Ein Haltebogen (`~`) auf der ersten Note der zweiten Klammer setzt die Note fort, die vor der ersten Klammer steht, nicht die letzte Note der ersten Klammer. Hier halten beide Klammern das C des zweiten Takts:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Oktavzeichen

`<+8>` spielt die folgende Musik dieses Systems eine Oktave höher und zeichnet 8va, `<-8>` eine Oktave tiefer mit 8vb. `<+0>` kehrt in die normale Lage zurück. Ein Zeichen ersetzt das vorige, sie addieren sich nie. Ein schließendes Tag gibt es nicht.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Artikulation und Ausdruck

Ein Bindebogen umschließt zwei oder mehr Noten mit einfachen Sternen. Jedes andere Zeichen steht in geschweiften Klammern direkt vor der Note, dem Akkord oder der Funktion, die es betrifft. Diese Vorsätze lassen sich kombinieren: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Eingabe | Bedeutung |
| --- | --- |
| `*1_2_ 3*` | Bindebogen |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, Tenuto, Akzent, Marcato, Fermate |
| `{ppp}` … `{fff}` | Dynamik: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dynamik des Herausgebers: klingt wie die einfache Angabe und wird in Klammern gedruckt |
| `3 {br}4` | Atemzeichen nach 3: Schreibe es vor die Note, die auf das Atmen folgt |
| `3 {cs}4` | Zäsur nach 3, genauso geschrieben |
| `{ap}[531]` | Arpeggierter Akkord |
| `{2}1` `{32}1` | Vorschlagsnoten vor der Note |
| `*{2}3*` | Bindebogen von der Vorschlagsnote zur Hauptnote. Die Sterne umschließen nur dieses Paar. |
| `{tr}3` | Triller mit der oberen Nebennote der Tonleiter. `{tr#}` / `{trb}` verändern sie. |
| `{mo}` / `{mo/}` | Pralltriller (oberer Mordent) / Mordent (unterer Mordent) |
| `{tm}` `{tm/}` `{tm//}` | Tremolo in Zweiunddreißigsteln, Achteln, Sechzehnteln |
| `{tn}5` / `{tn/}5` | Doppelschlag / umgekehrter Doppelschlag. `{tn#}` / `{tnb}` verändern die obere Nebennote. |
| `{cr}1` … `{/cr}4` | Crescendogabel. `{/cr}` schließt sie vor der Note, an der sie endet. |
| `{dim}1` … `{/dim}4` | Diminuendogabel, genauso geschlossen |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Akzentdynamik auf einer Note. Nach `{fp}` geht es piano weiter. |
| `{fe}0` `{f}0` | Fermate oder Dynamik auf einer Pause |
| `{ca}4` / `{(ca)}4` | Warnvorzeichen, ohne oder in Klammern. Der Klang bleibt unverändert. |
| `{f0}` … `{f5}` | Fingersatzziffer (0 = leere Saite). Bei einem Akkord eine Ziffer pro Note von unten: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Saitennummer im Kreis. `{f2}{s3}5` verbindet beides. |
| `·` `·_` `·'` | Unsichtbare Pause: hält den Zeitverlauf einer Stimme ein und druckt nichts, auch in einer Triole oder anderen Gruppe: `(1_·_3_)` |

Akzente klingen lauter, Staccato-Noten halb so lang. Solostreicher, Holz- und Blechbläser gestalten beides wie echte Spieler: Eine Staccato-Note springt an und verklingt sofort, ein Akzent setzt kräftig ein und beruhigt sich. Eine Gabel endet auch vor der nächsten Dynamikangabe oder Gabel ihrer Stimme. Eine Dynamikangabe wirkt in ihrer eigenen Stimme. Eine Stimme ohne eigene Dynamik folgt den Angaben der anderen Stimmen in ihrem System. `<groove=swing>` oder `<groove=inegal>` ändert die Ausführung, nicht die Notation. Swing verzögert jede Note, die auf einer Offbeat-Achtel beginnt, auch nach einer punktierten Note, einem Haltebogen oder einer Pause.

In der cde-Ansicht hat ein vollständiges Zeichenkürzel Vorrang vor einem Vorschlag: `{f}g` ist ein G im Forte. Den Vorschlag F schreibst du als `{f_}g`.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Weitere Zeichen für Tasteninstrumente.** Diese Zeichen stammen aus gedruckten Ausgaben für Tasteninstrumente. Die Verzierungen verwenden die Töne der Tonart und passen in den notierten Notenwert.

| Eingabe | Bedeutung (Beispieltöne in C-Dur) |
| --- | --- |
| `{mo~}5` | Langer Pralltriller: G A G A G |
| `{mo+}5` | Pralltriller, der von unten endet: G A G F G |
| `{upprall}5` | Von der unteren Nebennote aus, dann zweimal von oben: F G A G A G |
| `{upmordent}5` | Ebenso, mit einem weiteren Anstieg von unten am Ende: F G A G A G F G |
| `{downprall}5` | Von oben, über die untere Nebennote: A G F G A G |
| `{downmordent}5` | Ebenso, mit einem weiteren Anstieg von unten am Ende: A G F G A G F G |
| `{prallmordent}5` | Zweimal von oben, dann einmal von unten: A G A G F G |
| `{downprall+}5` | `{downprall}` mit einer um einen Halbton erhöhten unteren Nebennote: A G F♯ G A G |
| `{prallmordent+}5` | `{prallmordent}` mit zwei um einen Halbton erhöhten Nebennoten: A♯ G A♯ G F♯ G |
| `{mordentturn}5` | Ein Mordent von unten, danach ein verzögerter Doppelschlag |
| `5 {lateturn+}5~` | Doppelschlag auf einer angebundenen Note: Die Note klingt im ersten Drittel weiter, dann folgt der Doppelschlag mit zwei um einen Halbton erhöhten Nebennoten. |
| `{ap+}[531]` | Ein durchgehendes Arpeggio vom tiefsten bis zum höchsten Ton durch beide Hände. Es steht vor dem Akkord jeder Hand. |
| `{lowerstaff}58` | In `<rh>`: druckt die Note im System der linken Hand. Gespielt wird sie weiterhin mit der rechten Hand. |
| `:\|{fe}` | Fermate über und unter dem Wiederholungszeichen einer Tastenstimme. Sie wird nur gedruckt, keine Note wird länger. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Bereiche.** Ein schließendes Zeichen nach der letzten Note macht aus `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` oder `{fe}` einen Bereich über alle Noten bis dorthin: `{st}1 2 3 4{/st}`. Ein Vorsatz ohne eigenes schließendes Zeichen bezeichnet weiterhin eine einzige Note. Bereiche dürfen über Taktstriche reichen und sich überlagern: `{st}{ac}1 2{/ac} 3{/st}`. Für Dynamik gibt es keine Bereichsform, denn eine Dynamikangabe gilt bis zur nächsten.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

**Stichnoten** werden gespielt, aber nicht gesungen, etwa ein Vorspiel, das im Gesangssystem steht. `{cu}` … `{/cu}` druckt sie in normaler Größe, `{cu-}` … `{/cu-}` klein. Sie erklingen auf dem Klavier, Chimera singt sie nie, und Liedtextzeilen überspringen sie. Der Text braucht für sie also kein `*`. Wo Stichnoten gleichzeitig mit gesungenen Noten liegen, schreibe sie in eine andere Stimme (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` und `{cs}` gehören zur vorigen Note des Systems und brauchen eine Note danach. Den Zeitverlauf ändern sie nicht. Eine Chorstelle mit Tempowörtern, einer Dynamik des Herausgebers, Atemzeichen, Zäsur und Liedtext über dem System:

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

<a id="10-drums-and-percussion"></a>

## 10. Schlagzeug und Perkussion

`<d>` ist ein Schlagzeug, `<r>` ein einzeiliges Perkussionssystem. In `<d>` hat jedes Instrument einen Buchstaben. Die Zahlen 1–9 geben dieselben Buchstaben ein.

| Taste | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buchstabe | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Klang | Bassdrum | Snare | geschlossene Hi-Hat | tiefes Tom | mittleres Tom | hohes Tom | Crashbecken | Ridebecken | offene Hi-Hat |

Ein Großbuchstabe setzt einen Akzent (`S`). `[kx]` schlägt beides zusammen, `(k_s_x_)` ist eine Triole, `{s}s` ein Vorschlag, `{tm}s` ein Wirbel und `0` eine Pause. `·` lässt einen Schlag still, ohne eine Pause zu zeichnen. `<ly:d>` schreibt den Handsatz wie `R L R L`. Weitere Anschläge: `sb` Ghost Note auf der Snare, `s#` Cross-Stick, `kb` akustische Bassdrum, `xb` Hi-Hat mit dem Pedal, `r#` Glocke des Ridebeckens, `c#` Splashbecken und `rb` Chinabecken.

In `<r>` stehen die Zahlen für Perkussionsinstrumente. `b` oder `#` hinter der Zahl ergibt je einen weiteren Klang:

| Zahl | allein | mit `b` | mit `#` |
| --- | --- | --- | --- |
| `1` | Maracas | Cabasa | Vibraslap |
| `2` | Cowbell | Tiefe Agogô | Hohe Agogô |
| `3` | Triangel offen | Triangel gedämpft | Tiefe Conga |
| `4` | Hohe Bongo | Tiefe Bongo | Hohe Conga offen |
| `5` | Güiro kurz | Hohe Conga gedämpft | Güiro lang |
| `6` | Hoher Holzblock | Tiefer Holzblock | Hohe Timbale |
| `7` | Händeklatschen | Kurzer Pfiff | Langer Pfiff |
| `8` | Claves | Cuíca gedämpft | Tiefe Timbale |
| `9` | Tamburin | Gedämpftes Tamburin | Cuíca offen |

Die Buchstaben des Schlagzeugs gelten auch in `<r>`, und `t` ist dort ein Tamburin. In `<d>` schreibst du ein Perkussionsinstrument mit seinem Namen in geschweiften Klammern, etwa `{claves}`, `{hi-bongo}` oder `{hand-clap}`.

**Vortragszeichen.** Beide Zeilen nehmen `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` sowie Dynamik, Gabeln und Bereiche aus Abschnitt 9 an: `{mf}c--- | {f}c--- |` oder `{st}1 2{/st} {ac}8 {fe}0 |`. Ein Akzent macht denselben Klang lauter. Bindebögen und Verzierungen mit Tonhöhe wie `{tr}` gehören nicht hierher.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

<a id="11-guitar-tab"></a>

## 11. Gitarrentabulatur

Eine Tabulaturzeile enthält genaue Saiten und Bünde. Ein Griff in geschweiften Klammern nennt die Saiten von der tiefsten (6. Saite) zur höchsten (1. Saite). `-` lässt eine Saite aus, `x` ist ein abgedämpfter Anschlag. Die Bünde 0–11 heißen `0123456789AB`, ein Punkt darüber addiert 12.

Tippe `_` oder `__` nach dem Griff. Script setzt eine oder zwei Linien unter jeden gespielten Bund und jedes abgedämpfte `x`. So wird `{-3----}_` zu `{-3̲----}` und `{0--23-}__` zu `{0̳--2̳3̳-}`. Eine punktierte Achtel tippst du mit `_'`. Der Apostroph steht einmal nach der schließenden Klammer, wie in `{-3̲----}'` oder `{-3̲2̲0̲1̲0̲}'`. Eine punktierte Viertel schreibst du als `{x32010}'`. Ein verlängerndes `-` steht zuletzt, wie in `{x32010}'-`.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` und `<capo=2>` stellen das Instrument vor der Tabulatur ein. In der cde-Ansicht stehen dieselben Bünde als Buchstaben (`{-dcaba}`). Die vollständige Tabulaturgrammatik mit Lauten und doppelchörigen Saiten steht in der Tabulatur-Referenz des Editors.

Eine Tabulaturzeile darf umbrechen: Eine Zeile direkt darunter, die mit einem Griff beginnt, setzt sie ohne neues Tag fort. Eine kurze Klammer wie `{ff}` oder `{2}` am Zeilenanfang ist ein Ausdruckszeichen oder ein Vorschlag und kein Griff.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Zwei Punkte darüber addieren 24. Eine Zahl vor einem Griff legt diese Note auf die angegebenen Saiten: `<tb:g1> 1{----1-} 3{----5-} |`.

In einem Gitarrensystem steuern Fingersatz- und Saitennummern (Abschnitt 9) die automatische Tabulatur: `{f0}` verlangt eine leere Saite, `{f1}`–`{f4}` einen gegriffenen Ton und `{sN}` die Saite N. Geschriebene Tabulaturpositionen werden nicht verschoben.

<a id="12-document-options"></a>

## 12. Dokumentoptionen

| Tag | Wirkung |
| --- | --- |
| `<voicing=full>` | Automatische Stimmführung: Funktionen erhalten über eine ganze Phrase eine fließende Stimmführung. Geschriebene oberste Töne und Basstöne bleiben fest. |
| `<voicing=off>` | Voreinstellung: Jede Funktion steht in enger Lage unter ihrem obersten Ton. Passen nicht alle Töne in vier Stimmen, entfällt zuerst die reine Quinte, dann der Grundton eines Septakkords. Terz und Septime bleiben, und ein Hinweis meldet den fehlenden Ton. |
| `<fifth=omit>` / `<fifth=keep>` | Die automatische Stimmführung darf die reine Quinte weglassen / behält sie bei |
| `<doubling=omit>` / `<doubling=allow>` | Keine wiederholten Tonklassen in den Mittelstimmen / Verdopplungen erlaubt |
| `<third=omit>` | Powerchord ohne Terz |
| `<temperament=just>` | Stimmung der Wiedergabe: `equal` (Voreinstellung), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 in Hz, 380–480 (Voreinstellung 440) |

Ohne eines dieser Tags zu Quinte, Verdopplung und Terz behält die automatische Stimmführung vollständige Akkorde bei. Sobald du eines davon schreibst, schreibe sowohl `fifth` als auch `doubling`, damit das Ergebnis eindeutig ist.

<a id="13-typed-and-displayed-forms"></a>

## 13. Eingabe und Anzeige

Der Editor zeigt einige Zeichen als kombinierende Schriftzeichen an. Beide Schreibweisen bedeuten dasselbe, und Dateien dürfen beide verwenden.

| Eingabe | Anzeige |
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

Ein Vorzeichen wird als ein kombinierender Strich an der Vorzeichenposition gespeichert, gleich in welcher Reihenfolge du tippst: `4#9`, `49#` und `4̇#` werden alle zu `4̸̇`, und `3b9` wird zu `3̶̇`. Um in einer gespeicherten Datei nach Kreuzen oder Been zu suchen, suche nach dem Strich (U+0338 Kreuz, U+0336 Be). Eingefügter Text in zusammengesetzter Unicode-Form wie `ḃ` oder `ḅ` wird als `b` mit kombinierendem Oktavpunkt gelesen.

<a id="14-writing-a-correct-script"></a>

## 14. Ein korrektes Skript schreiben

Dieser Abschnitt sammelt die häufigsten Fehler von Menschen und KI-Assistenten und nennt jeweils die Regel, die sie vermeidet.

### In welcher Oktave eine Zahl liegt

Die Zahlen `1`–`7` ohne Oktavzeichen liegen in einer Oktave. Sie beginnt auf dem Grundton der Tonart, und dieser liegt auf oder über dem eingestrichenen C (C4), aber unter C5. `8` und `9` hinter einer Zahl versetzen sie eine Oktave nach unten oder oben. Sie sind nie Stufen.

| Tonart | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | H4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| a-Moll (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Kein System verschiebt die Lage für dich: `1` in `<b>` oder `<lh>` ist dieselbe Tonhöhe wie `1` in `<s>`. Schreibe den Bass und die linke Hand mit `8` oder `88`. Übliche Umfänge, in Zahlen für C: Sopran `1`–`59` (C4–G5), Alt `58`–`29` (G3–D5), Tenor `18`–`5` (C3–G4), Bass `388`–`1` (E2–C4), linke Hand am Klavier etwa `188`–`1` (C2–C4). Akkordsymbole in einem System (`[C]`, `[Am]`) erklingen in jedem System um das eingestrichene C. Eine linke Hand oder einen Bass schreibst du deshalb mit Zahlen.

### Einen Takt auszählen

Zähle jeden Takt in Vierteln. Die Summe muss der Taktart entsprechen: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Nur der Auftakt `<m0>` ist kürzer.

| Takt in 4/4 | Zählung | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | richtig |
| `3- 2 1-` | 2 + 1 + 2 = 5 | ein Schlag zu viel |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | richtig |

In 6/8 ist ein Schlag eine punktierte Viertel: `1' 2'`, `1_2_3_ 4_5_6_` und `1--` sind volle Takte.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Liedtext, der passt

In jedem Takt müssen die Silben zusammen mit `_` und `*` der Zahl der Noten entsprechen. Pausen und die zweite Note eines Haltebogens erhalten keine Silbe. Übernimm die Taktstriche der Musik in die Textzeile. Koreanisch, Japanisch und Chinesisch erhalten ein Zeichen pro Note, durch Leerzeichen getrennt.

### Wiederholungsklammern

`|>` bezeichnet nur den Anfang der ersten Klammer, die mit `:|` schließt. Die zweite Klammer beginnt direkt nach diesem Wiederholungszeichen und hat kein Anfangszeichen: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Nur eine zweite Klammer, die länger als ein Takt ist, braucht am Ende `>|` (oder `>||`). Ein Haltebogen in die zweite Klammer (`~` auf ihrer ersten Note) setzt die Note vor `|>` fort.

### Gitarre

Eine Tabulaturzeile ist die ganze Gitarrenstimme: Sie druckt Noten und Tabulatur, und sie klingt. Schreibe dieselben Akkorde nicht noch einmal in eine `<g>`-Zeile, sonst spielt die Gitarre sie doppelt. In einem Griff ist `-` eine Saite, die nicht gespielt wird, und `x` ein abgedämpfter, perkussiver Schlag: Ein offener D-Dur-Griff ist `{--0232}`, nicht `{xx0232}`.

### Kurze Checkliste

1. Eine Einstellungszeile mit Tempo, Taktart und Tonart. Molltonarten enden auf `m`.
2. Jede Musikzeile beginnt mit ihrem Systemtag. `<p>`, `<guitar>` und `<drum>` stehen allein auf ihrer Zeile.
3. Jeder Takt jedes Systems ergibt zusammen die Taktart, und alle Systeme einer Akkolade haben gleich viele Takte.
4. Bass und linke Hand verwenden `8` oder `88`. Die Stimmen behalten ihre Reihenfolge und ihren Umfang.
5. In Molltonarten `3b`, `6b` und `7b` für natürliches Moll, `7` nur für den Leitton.
6. Der Liedtext passt Takt für Takt zu den Noten.

---

TonalScript-Grammatik © 2026 TonalScript-Projekt. Dieses Dokument steht unter der Lizenz [Creative Commons Namensnennung 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Du darfst es mit Namensnennung weitergeben und bearbeiten, auch kommerziell. Die Namen „TonalScript“ und „TonalPad“ sind von dieser Lizenz nicht erfasst.
