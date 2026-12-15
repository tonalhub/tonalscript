# TonalScript-Grammatik

[Englisches Original](GRAMMAR.md) · Stand `da01fbe`

Mit TonalScript schreibst du Musik als Klartext: Melodie, Rhythmus, Harmonie, Liedtext, Akkordsymbole, Gitarrentabulatur und Schlagzeug. Eine TonalScript-Datei lässt sich in jedem Texteditor lesen, von Hand schreiben oder mit einem KI-Assistenten erstellen. Der [TonalScript-Editor](https://app.tonalscript.com/?lang=de) macht sie als Noten sichtbar und als Musik hörbar.

Dieser Leitfaden beschreibt **Grammatik 1.0** in TonalScript 0.20 (Dezember 2026). Alle vollständigen Beispiele in einem `tonalscript`-Block wurden mit der TonalScript-Engine geprüft. [Englisches Original](GRAMMAR.md)

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Inhalt: [Dokument](#1-dokument) · [Tonhöhe](#2-tonhöhe) · [Rhythmus](#3-rhythmus) · [Akkorde und Harmonie](#4-akkorde-und-harmonie) · [Notensysteme und Stimmen](#5-notensysteme-und-stimmen) · [Liedtext und Notentext](#6-liedtext-akkordsymbole-und-notentext) · [Form und Wiederholungen](#7-form-und-wiederholungen) · [Oktavzeichen](#8-oktavzeichen) · [Artikulation und Ausdruck](#9-artikulation-und-ausdruck) · [Schlagzeug und Perkussion](#10-schlagzeug-und-perkussion) · [Gitarrentabulatur](#11-gitarrentabulatur) · [Dokumentoptionen](#12-dokumentoptionen) · [Eingabe und Anzeige](#13-eingabe-und-anzeige) · [Alte Schreibweisen](#14-alte-schreibweisen) · [Skript prüfen](#15-skript-prüfen)

## 1. Dokument

Ein Dokument besteht aus Zeilen. Tags stehen in spitzen Klammern, etwa `<tempo=84>`, `<s>` oder `<ly>`.

| Zeile | Bedeutung |
| --- | --- |
| `# Title` | Titel. Nach demselben Muster stehen `## Subtitle` für den Untertitel, `### Composer` für den Komponisten, `#### Lyricist` für den Textautor, `##### Arranger` für den Bearbeiter und `###### Copyright` für den Copyright-Hinweis. Schreibe pro Zeile nur die jeweilige Angabe. Je Ebene zählt die erste Zeile. |
| `<tempo=84> <4/4> <1=C>` | Tempo in Vierteln pro Minute, Taktart und Tonart. |
| `<m1>` | Beginnt Takt 1 und eine neue Akkolade. `<m2>`, `<m3>` usw. beginnen spätere Takte. |
| `<s> 1 2 3 5 \|` | Musikzeile mit Systemtag und Noten. |
| Andere Textzeilen | Klartext. Er wird weder abgespielt noch in den Noten angezeigt. |

Eine Notenzeile ohne Tag setzt das darüber geschriebene System auch nach einer Leerzeile fort. Gibt es kein vorheriges System, gehört sie zu System 1. Beginne jede Musikzeile mit ihrem Systemtag und setze keine Notenzeilen mitten in einen Textabsatz.

### Einstellungen

- **Tempo** `<tempo=84>` gibt Viertel pro Minute an (30–240). Tempowörter dürfen vor der Zahl oder allein stehen. `<tempo=Allegro 120>` zeigt **Allegro** und ♩ = 120 an. `<tempo=Andante mosso>` zeigt den Text und behält das laufende Tempo bei. Am Stückanfang gilt in diesem Fall 60. Der Text beginnt mit einem Buchstaben. Eine Zahl am Ende gilt immer als Tempo. Schreibe daher „Tempo I“ statt „Tempo 1“.
- **Taktart** `<3/4>`, `<6/8>`. Zähler 1–16, Nenner 2, 4, 8 oder 16.
- **Tonart** `<1=C>`, `<1=F#>`, `<1=Bb>`. Molltonarten enden auf `m`, etwa `<1=Am>` oder `<1=C#m>`.

Eine Einstellung hinter einem Takttag gilt ab diesem Takt für alle Systeme, zum Beispiel `<m5><tempo=90><3/4><1=G>`. Steht davor eine Leerzeile und folgt unmittelbar eine Systemzeile, beginnt dort zugleich ein Abschnitt wie bei einer einzelnen `<m5>`-Zeile. Eine Stimme wie `<s.2>` oder eine Liedtextzeile, die dort erstmals vorkommt, beginnt also in Takt 5. Zwischen den Zeilen eines laufenden Abschnitts ändert sich nur die Einstellung.

### Auftakt

`<m0>` bezeichnet den Auftakt mit seiner tatsächlichen Länge. Darauf folgt `<m1>`.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

## 2. Tonhöhe

### Zahlen für Tonstufen

`1`–`7` bezeichnen die Durtonstufen über dem Grundton der Tonart, `0` eine Pause. In C ist `1` das mittlere C (C4).

| Eingabe | Bedeutung |
| --- | --- |
| `1 2 3 4 5 6 7` | In C: C D E F G A H (international B) |
| `19` / `18` | Eine Oktave höher bzw. tiefer. `199` hebt um zwei Oktaven. Entgegengesetzte Zeichen heben sich auf: `198` = `1`. |
| `4#` / `7b` | Einen Halbton höher bzw. tiefer. `##` und `bb` sind zulässig. |
| `0` | Pause |

Dieselbe Zahl bezeichnet dieselbe Tonhöhe, ob in der Melodie, als oberster Akkordton oder im Bass.

**In Moll schreibst du die Vorzeichen ausdrücklich.** Die Zahlen beziehen sich weiterhin auf die Durtonleiter mit demselben Grundton. Natürliches Moll lautet `1 2 3b 4 5 6b 7b`. In a-Moll ergibt `3` ohne weiteren Zusatz C♯, `3b` ergibt C. Das System erniedrigt keine Tonstufe automatisch.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Buchstaben für Tonnamen

In der Ansicht **cde** kannst du dieselbe Musik im Editor mit Tonnamen anzeigen und bearbeiten. Verwende `c d e f g a h` wie im Deutschen und in weiten Teilen Europas: `h` steht für H (international B), `hb` für B (B♭). Buchstaben ohne Vorzeichen folgen der Tonart. In A-Dur ergibt `a h c d e f g` die Töne A H C♯ D E F♯ G♯. Setze `♮` für ein Auflösungszeichen, `#` für ein absolutes Kreuz und `b` für ein absolutes Be. Die Oktavzeichen `9` und `8` sowie alle Rhythmuszeichen funktionieren wie bei Zahlen.

TonalScript speichert Dateien mit Zahlen. Der Wechsel zwischen beiden Ansichten ändert die Musik nicht. Wähle im Editor die für dich besser lesbare Ansicht und verwende in Dateien und KI-Antworten Zahlen. Eine Klartextdatei mit Buchstaben statt Tonstufen lässt sich nicht wie beabsichtigt abspielen, denn ein einzelnes `d` kann zum Beispiel als Akkord d gelesen werden. Tabulaturbünde in Buchstaben wie `{-dcaba}` bilden die Ausnahme und werden auch in Dateien erkannt.

## 3. Rhythmus

Eine Note ohne Zusatz ist eine Viertelnote. Rhythmuszeichen folgen auf die Tonhöhe.

| Eingabe | Bedeutung |
| --- | --- |
| `1` | Viertelnote |
| `1_` `1__` `1___` | Achtel, Sechzehntel, Zweiunddreißigstel. Jedes `_` halbiert den Wert. |
| `1'` | Punktierung. `1'` ist eine punktierte Viertel, `1_'` eine punktierte Achtel. |
| `1-` `1--` `1---` | Jedes `-` verlängert um eine Viertel. Daraus werden eine Halbe, eine punktierte Halbe und eine Ganze. |
| `1_ 1_~` | Haltebogen. `~` steht am zweiten Ton, der dieselbe Tonhöhe hat. |
| `(1_2_3_)` | Triole. Drei gleich lange Noten in der Zeit von zwei. |
| `0` `0_` `0-` | Für Pausen gelten dieselben Zeichen. |
| `\|` | Taktstrich. `\|\|` ergibt einen Doppelstrich. |

Direkt aneinandergeschriebene kurze Noten erhalten einen gemeinsamen Balken: `1_2_3_4_`. Mit einem Leerzeichen beginnt eine neue Balkengruppe: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

## 4. Akkorde und Harmonie

### Gleichzeitige Töne

Töne in eckigen Klammern erklingen gleichzeitig. Schreibe sie von oben nach unten oder in beliebiger Reihenfolge. In C ergibt `[531]` die Töne G E C. Rhythmuszeichen folgen nach der schließenden Klammer. `[531]-` dauert eine Halbe.

### Akkordsymbole im Notensystem

Ein Großbuchstabe nach `[` leitet ein klingendes Akkordsymbol ein: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Verwende internationale Grundtöne. B ist der Ton H, Bb das deutsche B (B♭). Kleinbuchstaben in eckigen Klammern stehen nur in der **cde**-Ansicht für einzelne Töne. In einer Datei schreibst du sie als Zahlen, etwa `[531]`. Einen Durakkord mit hinzugefügter Sexte schreibst du als Mollseptakkord über demselben Basston, also `[Am7/C]` anstelle von `[C6]`. Gängige Schreibweisen wie `CM7`, `C^7`, `Cmin7`, `Cø7` und `C°7` sind zulässig.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Harmonische Funktionen

Eine Funktion benennt den Akkord nach seiner Rolle in der Tonart. Großbuchstaben stehen für Dur, Kleinbuchstaben für Moll.

| Eingabe | In C-Dur |
| --- | --- |
| `T` `S` `D` | Tonika C, Subdominante F, Dominante G (Dur) |
| `t` `s` `d` | c-Moll, f-Moll, g-Moll |
| `DD` / `SS` | Doppeldominante (D-Dur) bzw. Doppelsubdominante (B♭-Dur) |
| `Tp` `Sp` `Dp` | Mollparallelen a-Moll, d-Moll, e-Moll |
| `TP` | A-Dur |
| `Tg` `Dg` | Gegenklänge e-Moll, h-Moll |
| `N` / `n` | Einen Halbton höher: D♭-Dur bzw. D♭-Moll |
| `Dv` | Verminderter Dreiklang H D F |
| `Dvv` | Verminderter Septakkord H D F A♭. `DV` bezeichnet denselben Akkord. |

Die Buchstaben nach dem ersten ändern den Akkord nach diesem Muster.

| Buchstabe | Ausgehend von Dur | Ausgehend von Moll |
| --- | --- | --- |
| `p` / `P` | Grundton eine kleine Terz tiefer | Grundton eine kleine Terz höher |
| `g` / `G` | Grundton eine große Terz höher | Grundton eine große Terz tiefer |
| `N` / `n` | Grundton einen Halbton höher | Grundton einen Halbton höher |
| `v` | Grundton eine große Terz höher, vermindert | Gleicher Grundton, vermindert |
| `v` nach `v` | Ergänzt die verminderte Septime | |

Ein großer Relationsbuchstabe ergibt Dur, ein kleiner Moll.

- Eine Funktionsbezeichnung umfasst höchstens drei Buchstaben. `v` zählt dabei nicht mit.
- Nur `DD` und `SS` wiederholen einen Buchstaben. Ein weiteres `T`, `S` oder `D` beginnt einen neuen Akkord. `TSD` ergibt also `T S D`.
- Relationsbuchstaben werden nicht wiederholt. `Tpp` ergibt keinen Akkord.
- Der Rhythmus steht hinter der Funktion. `T_` dauert eine Achtel, `T_S_D_` ergibt drei Achtelakkorde.

**Akkordfarbe und Septimen** stehen hinter der Funktionsbezeichnung.

| Eingabe | Akkord über C |
| --- | --- |
| `T'` / `T"` | Septakkord C E G B♭ (C7) bzw. Durakkord mit großer Septime C E G H (Cmaj7) |
| `T~` | Quartvorhalt C F G |
| `T9` | Sekundvorhalt C D G |
| `T99` | Übermäßiger Dreiklang C E G♯ |
| `T8` / `T88` | Drop-2- bzw. Drop-3-Lage |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Sopran, Funktion und Bass (SFB)

Eine Zahl vor der Funktion bestimmt den **obersten Ton**. Die übrigen Akkordtöne liegen darunter. Eine Zahl nach der Funktion bestimmt den **Bass**. Anstelle eines ausgeschriebenen Basstons kann ein Zeichen am Ende die Umkehrung bestimmen.

| Eingabe | Ergebnis in C |
| --- | --- |
| `5T` | C-Dur mit G oben: G E C |
| `19T` | C5 oben: C5 G4 E4 |
| `5T1.` | G oben, C4 ausdrücklich im Bass |
| `19T18.` | C5 G4 E4 über C3 |
| `T.` `T,` `T:` `T;` | Grundton, Terz, Quinte oder Septime im Bass |
| `T/` `T\` | Sekunde bzw. Quarte im Bass |

Das Basszeichen setzt den Basston in die nächstgelegene Lage unter dem Akkord. Ein Akkord hat höchstens vier klingende Töne.

Ein vorgegebener oberster Ton außerhalb des einfachen Dreiklangs ergänzt den Akkord. `4T` ergibt den Quartvorhalt C F G, `7T` ergänzt die große Septime, `6T` spielt den Akkord auf Stufe 6 (a-Moll, auch `6Tp`) und `2T` behält die Terz und fügt die None hinzu (C E G D). Ein ausdrücklich gesetztes Zeichen hat Vorrang. `2T9` ergibt einen Sekundvorhalt.

Die Harmonie übernimmt die Länge des ersten obersten Tons, sonst die des ersten Basstons. Ohne solche Angaben gilt der Rhythmus der Funktion, standardmäßig eine Viertel.

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

## 5. Notensysteme und Stimmen

| Tag | Notensystem |
| --- | --- |
| `<1>` `<2>` `<3>` | Nummerierte Systeme im Violinschlüssel, in Zahlenfolge |
| `<s>` `<a>` `<t>` `<b>` | Sopran, Alt, Tenor (Violinschlüssel 8vb), Bass |
| `<p>`, dann `<rh>` und `<lh>` | Klaviersystem für rechte und linke Hand |
| `<g>` | Gitarrensystem mit Tabulatur |
| `<d>` / `<r>` | Schlagzeug bzw. einliniges Perkussionssystem |

Eine Zahl nach dem Buchstaben bezeichnet ein weiteres System desselben Typs (`<s2>`, `<rh2>`). Ein Punkt fügt im selben System eine unabhängige Stimme hinzu, etwa `<s.2>` oder `<rh.2>`. Instrumententags in einer eigenen Zeile bestimmen den Klang, zum Beispiel `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>` oder `<vocal>`.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Generalbass in einer eigenen Stimme

Eine Stimme kann den Bass aus einer anderen Stimme übernehmen. Ergänze im Stimmtag `bass=` mit ihrer Bezeichnung. Jede Funktion ohne eigene Oberstimme, ohne ausgeschriebenen Bass und ohne Basszeichen stützt sich auf den Basston, der bei ihrem Einsatz in der angegebenen Stimme klingt. Er bestimmt die Umkehrung über Grundton, Terz, Quinte oder Septime. Bei anderen Tönen bleibt die Grundstellung. Die drei Oberstimmen liegen eng ab F3 aufwärts. Die Bassstimme allein spielt den Bass.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Hier steht das zweite `T` über E3 und wird zu `T,`. Ein `D` über der Septime F unter G ergibt V⁴₂. Funktionen mit ausgeschriebenen Zahlen oder Basszeichen behalten diese Angaben. Schreibe `bass=` einmal. In späteren Zeilen genügt `<rh.2>`. Die automatische Stimmführung (`<voicing=full>`) wählt weiterhin passende Lagen über diesem Bass. Bei automatischer Stimmführung mit `<doubling=omit>` wiederholen die Oberstimmen die Tonklasse des Basses nicht und bewegen sich daher nicht in Oktaven mit ihm. Ein Dreiklang behält seine übrigen beiden Töne, über dem Grundton also Terz und Quinte. `<fifth=omit>` lässt die Quinte nur weg, wenn zwei Töne in den Oberstimmen übrig bleiben, etwa Terz und Septime im Septakkord.

Für Akkordbezeichnungen gilt dieselbe Regel. Liegt im Bass eines anderen Systems die Septime eines geschriebenen Akkords, erkennt die Analyse einen Septakkord. Das gilt auch, wenn die automatische Stimmführung die Quinte weglässt.

### Begleitung unter einer Oberstimme und Paarung der Klavierhände

Eine Stimme mit `top=` ist das Spiegelbild einer Generalbassstimme: Schreibe `top=` und die Bezeichnung einer Stimme. Jede Funktion ohne eigenen obersten Ton steht dann unter dem Ton, der bei ihrem Einsatz in dieser Stimme klingt. Die angegebene Stimme spielt diesen obersten Ton. Die Stimme mit `top=` spielt darunter einen Akkord, den eine Hand greifen kann: den Bass in der Basslage (etwa E2–D3) und zwei Mittelstimmen eng über dem Bass, alle unter dem obersten Ton. Eine Funktion ohne Basszeichen steht in Grundstellung. Basszeichen und ausgeschriebene Basszahlen bestimmen weiterhin den Bass. Ist der oberste Ton kein Akkordton (ein Durchgangston), bestimmt er nur die Lage. Wo die angegebene Stimme pausiert, bleibt der Akkord tief und spielt alle Akkordtöne selbst. Eine Stimme erhält entweder `bass=` oder `top=`.

Im Klaviersystem (`<p>`) bilden die beiden Hände ohne Attribut ein Paar. Eine Funktion ohne Zahlen in `<lh>` steht genau wie mit `top=` unter dem Ton der rechten Hand, eine Funktion ohne Zahlen in `<rh>` genau wie mit `bass=` über dem Ton der linken Hand. Stimmen bilden Paare nach ihrer Nummer (`<rh.2>` mit `<lh.2>`). Schreiben beide Hände Funktionen, entsteht kein Paar. Ausgeschriebene oberste Töne, ausgeschriebene Basstöne und Akkorde in eckigen Klammern bleiben genau wie geschrieben. Schreibe `top=` oder `bass=` für eine andere Stimme sowie für Orgel-, Cembalo- und Chorstimmen, die nie automatisch Paare bilden.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Hier spielt die linke Hand G2 D3 G3 unter H4, C3 E3 G3 unter A4, D3 F♯3 A3 unter G4 und G2 D3 H3 unter F♯4. F♯4 ist ein Durchgangston, daher bleibt der Akkord eine einfache Tonika.

Jedes System hat seinen eigenen Zeitverlauf. Takttags richten Systeme aneinander aus. Schreibe `<m2>` vor den zweiten Takt jedes Systems oder setze eine eigene Zeile mit `<m2>` vor die Systeme derselben Akkolade.

## 6. Liedtext, Akkordsymbole und Notentext

Datenzeilen folgen auf das Notensystem, zu dem sie gehören. Die Angabe nach `:` nennt das System ausdrücklich.

| Zeile | Bedeutung |
| --- | --- |
| `<ly> …` | Liedtext mit einer Silbe pro Note. `<ly:s>` gehört zum Sopran, `<ly2:s>` ist die zweite Strophe. `<ly^:s>` erscheint über dem System. |
| `<ch> …` | Akkordsymbole über dem System. Sie erklingen nicht. |
| `<fn> …` | Harmonische Funktionen als römische Stufen unter dem untersten System. Sie erklingen nicht. |
| `<tx> … </tx>` | Eine Zeile Text in den Noten. |
| `<pd> …` | Haltepedal für Klavier oder Nachklingen für Gitarre, ein Zeichen pro Note. Die Zeile enthält keine eigenen Töne. |
| `<tb:g1> …` | Gitarrentabulatur für System `g1` (Abschnitt 11). |

**Liedtext.** Trenne Silben mit Leerzeichen und übernimm die Taktstriche der Musik. Ein Bindestrich am Silbenende verbindet ein Wort (`Morn- ing`). `_` zieht die vorige Silbe über die nächste Note, `*` lässt eine Note frei. Ein `^` hinter der Strophenangabe (`<ly^:s>`, `<ly2^:s.2>`) setzt den Text über das System, etwa für ein Solo im selben System wie der Chor.

**Akkordsymbole.** Stehen in einem Takt nur Akkorde, teilen sie ihn gleichmäßig. In 4/4 liegt G bei `[C] [G]` auf Schlag 3. Sobald ein Haltezeichen, eine Pause oder ein Rhythmuszeichen im Takt steht, gelten die Notenwerte. Ohne Zusatz dauert ein Akkord eine Viertel, jedes `-` verlängert ihn um eine Viertel und `0` ist eine Viertelpause. Daher liegt bei `[C] - - [G]` das G auf Schlag 4. `·` blendet das Symbol auf seinem Schlag aus. Eine `<ch>`-Zeile beschriftet die Noten. Klingende Akkorde gehören in eine Systemzeile.

**Harmonische Funktionen als Beschriftung.** `<fn> T | D' T |` zeigt in C die Stufen I, V⁷, I. In einer `<fn>`-Zeile bedeutet `D` Dominante, in `<ch>` den D-Dur-Akkord. Für `<fn>` gelten dieselben Rhythmusregeln wie für Akkordsymbole. `<fn> T - - D |` setzt I auf Schlag 1 und V auf Schlag 4. `T_` und `D__` verkürzen die Funktion wie im Notensystem. Eckige Klammern bezeichnen konkrete Akkordsymbole. Schreibe Funktionen ohne Klammern.

**Notentext.** Eine eigene Zeile mit `<tx> rit. </tx>` bezieht sich auf den ersten Takt der vorigen Musikzeile. Mit `<tx> <m5> a tempo </tx>` gibst du den Takt an. Innerhalb einer Musikzeile bezieht sich der Text auf den jeweiligen Schlag. Angaben zur Besetzung wie „Tutti“, „Solo“, „S solo“ und „Chor“ erscheinen fett. Vortragsangaben wie „cresc.“, „dim.“, „rit.“, „poco a poco cresc.“ und „(cresc.)“ erscheinen kursiv.

**Pedal.** In einer `<pd>`-Zeile steht ein Zeichen pro Anschlag. `P` tritt das Haltepedal bei dieser Note. Ein weiteres `P` bei bereits getretenem Pedal wechselt es. `*` löst das Pedal nach der Note. `-` behält den Zustand bei. `|` kann Takte trennen. Am Klavier gilt das Pedal für beide Hände und erscheint als Pedalklammer. Im Gitarrensystem lässt dieselbe Zeile die Saiten weiterklingen. Wiedergabe, MIDI-Export und MIDI-Ausgang folgen den Zeichen (CC64). Die Noten bleiben dabei gleich. Bei Orgel, Cembalo und anderen Tasteninstrumenten ohne Haltepedal bleibt die Zeile gespeichert, ist aber unsichtbar und stumm.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Zeilenumbrüche.** Liedtext, Akkordsymbole und Pedalzeichen dürfen mit passendem schließendem Tag über mehrere Zeilen laufen und gelten als eine Zeile: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Systemtags werden nie geschlossen. Eine Tabulaturzeile wird ohne schließendes Tag fortgesetzt, wenn die nächste Zeile direkt mit einem Griff beginnt (Abschnitt 11).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

## 7. Form und Wiederholungen

| Eingabe | Bedeutung |
| --- | --- |
| `\|: … :\|` | Einmal wiederholen (zwei Durchgänge) |
| `:\|*3` | Insgesamt drei Durchgänge (zulässig sind 2–16) |
| `\|>` … `:\|` | Erste Klammer. Die zweite folgt auf das Wiederholungszeichen. Eine längere zweite Klammer endet offen mit `>\|` oder geschlossen mit `>\|\|`. |
| `%` | Vorigen Takt wiederholen. Das Zeichen steht allein im Takt. |
| `\|\|` | Doppelstrich |
| `<m8><d.c. al fine>` | Sprünge an einem Takt: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Abschnitt A beginnt in Takt 1. `@[>ABBA]` bestimmt die Abspielreihenfolge. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

Ein Haltebogen (`~`) auf der ersten Note der zweiten Klammer setzt die Note fort, die vor der ersten Klammer steht, nicht die letzte Note der ersten Klammer. Hier halten beide Klammern das C des zweiten Takts:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

## 8. Oktavzeichen

`<+8>` spielt die folgenden Noten des Systems eine Oktave höher und zeichnet 8va. `<-8>` spielt sie eine Oktave tiefer und zeichnet 8vb. `<+0>` führt in die normale Lage zurück. Ein Oktavzeichen löst das vorherige ab, addiert sich nie dazu und hat kein schließendes Tag.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

## 9. Artikulation und Ausdruck

Ein Bindebogen umschließt mindestens zwei Noten mit je einem Stern. Die übrigen Zeichen stehen in geschweiften Klammern unmittelbar vor der betreffenden Note, dem Akkord oder der Funktion. Mehrere Zeichen lassen sich kombinieren, etwa `{mf}{st}1` oder `{p}*1_2_ 3*`.

| Eingabe | Bedeutung |
| --- | --- |
| `*1_2_ 3*` | Bindebogen |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, Tenuto, Akzent, Marcato, Fermate |
| `{ppp}` … `{fff}` | Dynamik: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Redaktionell ergänzte Dynamik. Sie klingt wie die entsprechende Angabe ohne Klammern und erscheint im Notenbild in Klammern. |
| `3 {br}4` | Atemzeichen nach 3. Schreibe es unmittelbar vor der nächsten Note. |
| `3 {cs}4` | Zäsur nach 3, nach demselben Muster. |
| `{ap}[531]` | Arpeggierter Akkord |
| `{2}1` `{32}1` | Vorschlagsnoten vor der Hauptnote |
| `{tr}3` | Triller mit der oberen Nachbarnote der Tonleiter. `{tr#}` bzw. `{trb}` verändert diese. |
| `{mo}` / `{mo/}` | Oberer bzw. unterer Mordent |
| `{tm}` `{tm/}` `{tm//}` | Tremolo in Zweiunddreißigsteln, Achteln bzw. Sechzehnteln |
| `{tn}5` / `{tn/}5` | Doppelschlag bzw. umgekehrter Doppelschlag. `{tn#}` bzw. `{tnb}` verändert die obere Nachbarnote. |
| `{cr}1` … `{/cr}4` | Crescendogabel. `{/cr}` schließt sie vor der Note, an der sie endet. |
| `{dim}1` … `{/dim}4` | Diminuendogabel, auf dieselbe Weise geschlossen |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Akzentdynamik auf einer Note. Nach `{fp}` geht es piano weiter. |
| `{fe}0` `{f}0` | Fermate bzw. Dynamik auf einer Pause |
| `{ca}4` / `{(ca)}4` | Warnvorzeichen, ohne bzw. mit Klammern. Der Klang ändert sich nicht. |
| `{f0}` … `{f5}` | Fingersatzziffer (0 = leere Saite). Bei einem Akkord steht eine Ziffer pro Note von unten: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Saitennummer im Kreis. `{f2}{s3}5` kombiniert beides. |
| `·` `·_` `·'` | Unsichtbare Pause. Sie hält die Zeit einer Stimme ein und erscheint nicht im Notenbild. |

Akzente erklingen lauter, Staccato-Noten halb so lang. Eine Gabel endet außerdem vor der nächsten Dynamikangabe oder Gabel ihrer Stimme. Eine Dynamikangabe wirkt in ihrer eigenen Stimme. Eine Stimme ohne eigene Dynamik folgt den Angaben der anderen Stimmen in ihrem System. `<groove=swing>` oder `<groove=inegal>` verändert die Wiedergabe bei unverändertem Notenbild. Swing verzögert jede Note, die auf einer unbetonten Achtelposition beginnt, auch nach einer punktierten Note, einem Haltebogen oder einer Pause.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Bereiche.** Ein schließendes Zeichen nach der letzten Note macht aus `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` oder `{fe}` einen Bereich über alle Noten bis zu diesem Zeichen: `{st}1 2 3 4{/st}`. Ohne eigenes schließendes Zeichen markiert ein solches Zeichen weiterhin nur eine Note. Bereiche dürfen über Taktstriche reichen und sich überlagern: `{st}{ac}1 2{/ac} 3{/st}`. Für Dynamik gibt es keine Bereichsform, denn eine Dynamikangabe gilt bis zur nächsten.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

**Stichnoten** werden gespielt, aber nicht gesungen, etwa ein Vorspiel, das im Gesangssystem notiert ist. `{cu}` … `{/cu}` druckt sie in normaler Größe, `{cu-}` … `{/cu-}` klein. Sie erklingen auf dem Klavier, Chimera singt sie nie, und Liedtextzeilen überspringen sie, sodass der Text für sie kein `*` braucht. Wo Stichnoten gleichzeitig mit gesungenen Noten erklingen, schreibe sie in eine andere Stimme (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` und `{cs}` gehören zur vorigen Note im selben System und brauchen eine nachfolgende Note. Sie ändern das Timing nicht. Das folgende Chorbeispiel verbindet ein Tempowort, redaktionelle Dynamik, Atemzeichen, Zäsur und Liedtext über dem System.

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

## 10. Schlagzeug und Perkussion

`<d>` bezeichnet das Schlagzeug, `<r>` ein einliniges Perkussionssystem. Jedes Instrument hat einen Buchstaben, der sich auch mit einer der Zahlen 1–9 eingeben lässt.

| Taste | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Buchstabe | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Klang | Bassdrum | Snare | geschlossene Hi-Hat | tiefe Tom | mittlere Tom | hohe Tom | Crashbecken | Ridebecken | offene Hi-Hat |

Großbuchstaben setzen Akzente (`S`). `[kx]` ist ein gleichzeitiger Anschlag, `(k_s_x_)` eine Triole, `{s}s` ein Vorschlag, `{tm}s` ein Wirbel und `0` eine Pause. `·` lässt einen Schlag frei, ohne ein Pausenzeichen zu zeichnen. In `<r>` steht `t` für Tamburin. Schreibe den Handsatz mit `<ly:d>`, etwa `R L R L`. Weitere Anschläge: `sb` leise Snare (Ghost Note), `s#` Cross-Stick, `k̶` akustische Bassdrum, `x̶` Pedal-Hi-Hat und `r̸` Glocke des Ridebeckens.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
```

## 11. Gitarrentabulatur

Eine Tabulaturzeile gibt Saiten und Bünde genau vor. Die Zeichen in geschweiften Klammern laufen von der tiefsten Saite (6) zur höchsten (1). `-` lässt eine Saite aus, `x` bezeichnet einen abgedämpften Anschlag. Die Bünde 0–11 heißen `0123456789AB`. Ein Punkt darüber addiert 12. Der Notenwert folgt auf die Klammer.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` und `<capo=2>` stehen vor der Tabulatur und bestimmen Stimmung und Kapodaster. In der **cde**-Ansicht erscheinen dieselben Bünde als Buchstaben, etwa `{-dcaba}`. Die vollständige Tabulatur-Referenz im Editor behandelt auch Lauten und Saitenchöre.

Eine Tabulaturzeile darf umbrechen. Beginnt die direkt folgende Zeile mit einem Griff, braucht sie kein neues Tag. Kurze Angaben in Klammern wie `{ff}` oder `{2}` am Zeilenanfang stehen für Ausdruckszeichen oder Vorschläge und zählen nicht als Griff.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Zwei Punkte darüber addieren 24. Eine Zahl vor dem Griff schreibt den betreffenden Ton auf die angegebenen Saiten: `<tb:g1> 1{----1-} 3{----5-} |`.

Im Gitarrensystem steuern Fingersatzziffern und Saitennummern (Abschnitt 9) die automatische Tabulatur: `{f0}` verlangt eine leere Saite, `{f1}`–`{f4}` einen gegriffenen Ton und `{sN}` die Saite N. Ausgeschriebene Tabulaturpositionen werden nicht verschoben.

## 12. Dokumentoptionen

| Tag | Wirkung |
| --- | --- |
| `<voicing=full>` | Automatische Stimmführung über die ganze Phrase. Geschriebene Ober- und Basstöne bleiben fest. |
| `<voicing=off>` | Voreinstellung. Jede Funktion erklingt in enger Lage unter ihrem obersten Ton. |
| `<fifth=omit>` / `<fifth=keep>` | Die automatische Stimmführung darf die reine Quinte weglassen bzw. behält sie bei. |
| `<doubling=omit>` / `<doubling=allow>` | Tonklassen in den Mittelstimmen werden nicht verdoppelt bzw. dürfen verdoppelt werden. |
| `<third=omit>` | Powerchord-Lage ohne Terz |
| `<temperament=just>` | Stimmung bei der Wiedergabe: `equal` (Voreinstellung), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | Kammerton A4 in Hertz, 380–480 (Voreinstellung 440) |

Ohne Angaben zu Quinte und Verdopplung verwendet die automatische Stimmführung vollständige Akkorde. Wenn du eine dieser Optionen schreibst, gib sowohl `fifth` als auch `doubling` an, damit das Ergebnis eindeutig ist.

## 13. Eingabe und Anzeige

Einige Zeichen zeigt der Editor als kombinierende Schriftzeichen an. Beide Schreibweisen haben dieselbe Bedeutung und funktionieren in Dateien.

| Eingabe | Anzeige |
| --- | --- |
| `19` / `18` | `1̇` / `1̣` |
| `4#` / `7b` | `4̸` / `7̶` |
| `1_` / `1__` | `1̲` / `1̳` |
| `Dv` | `D̸` |
| `T9` / `T99` | `Ṫ` / `T̈` |
| `T8` / `T88` | `Ṭ` / `T̤` |
| `T~` | `T̃` |
| `Dvv` / `DV` | `D̸v` |
| `T'` / `T"` | `T’` / `T”` |

Ein Vorzeichen wird unabhängig von der Eingabereihenfolge als kombinierender Strich an der Vorzeichenposition gespeichert. `4#9`, `49#` und `4̇#` werden zu `4̸̇`, `3b9` wird zu `3̶̇`. Suche in einer gespeicherten Datei nach dem Strich (U+0338 für Kreuz, U+0336 für Be). Zusammengesetzte Unicode-Zeichen wie `ḃ` und `ḅ` werden beim Einfügen als `b` mit kombinierendem Oktavpunkt gelesen.

## 14. Alte Schreibweisen

Die folgenden älteren Schreibweisen gehören nicht zur Grammatik. Schreibe sie nicht. Beim Öffnen einer alten Datei setzt der Editor sie einmalig um.

| Alt | Aktuell |
| --- | --- |
| `<title="…">`, `<composer="…">` | `# Title`, `### Composer` |
| `<tab> … </tab>` | `<tb:g1> …` |
| `<C:s1>`, `<L>`, `<s1-ly>` | `<ch:s1>`, `<ly>`, `<ly:s1>` |
| `</+8>`, `</-8>` | `<+0>` |
| `**…**`, `***…***` | `{ac}`, `{st}` vor jeder Note (alte Sternfolgen werden mit einem Hinweis entfernt) |
| `:\|x3`, `:\|×3` | `:\|*3` (die alte Form spielt weiterhin und wird nicht umgeschrieben) |
| Kommentarzeilen mit `#` | Zeilen mit Klartext |

## 15. Skript prüfen

Hier findest du typische Fehler beim Schreiben mit und ohne KI und die Regeln, mit denen du sie vermeidest.

### In welcher Oktave liegt die Zahl?

Die Zahlen `1` bis `7` liegen in einer Oktave. Sie beginnt auf dem Grundton der Tonart im Bereich von C4 (mittleres C) bis unter C5. Eine nachgestellte `8` versetzt den Ton um eine Oktave nach unten, eine `9` nach oben. Beide Zeichen sind keine Tonstufen.

| Tonart | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | H4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| a-Moll (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Die Notenzeile ändert die Lage nicht. `1` in `<b>` oder `<lh>` klingt genauso hoch wie in `<s>`. Setze im Bass und in der linken Hand selbst `8` oder `88`. Übliche Umfänge in C-Dur sind Sopran `1` bis `59` (C4–G5), Alt `58` bis `29` (G3–D5), Tenor `18` bis `5` (C3–G4), Bass `388` bis `1` (E2–C4) und für die linke Hand am Klavier etwa `188` bis `1` (C2–C4). Akkordsymbole wie `[C]` und `[Am]` erklingen in jeder Zeile um das mittlere C. Schreibe Bass und linke Hand deshalb mit Zahlen.

### Taktlänge prüfen

Zähle in Viertelnoten. Die Summe muss zur Taktart passen. Für 2/4 sind es 2, für 3/4 und 6/8 jeweils 3, für 4/4 und 2/2 jeweils 4, für 9/8 sind es 4½ und für 12/8 sind es 6. Nur der Auftakt `<m0>` darf kürzer sein.

| Takt im 4/4-Takt | Zählung | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | richtig |
| `3- 2 1-` | 2 + 1 + 2 = 5 | ein Schlag zu viel |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | richtig |

Im 6/8-Takt entspricht ein Schlag einer punktierten Viertelnote. `1' 2'`, `1_2_3_ 4_5_6_` und `1--` füllen jeweils einen Takt.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Liedtext anpassen

Zähle in jedem Takt die Silben sowie `_` und `*`. Ihre Summe muss der Zahl der Noten entsprechen. Pausen und die zweite Note eines Haltebogens zählen nicht mit. Übernimm die Taktstriche der Musik in die Textzeile. Schreibe bei koreanischem, japanischem und chinesischem Text ein Zeichen pro Note, jeweils mit Leerzeichen dazwischen.

### Wiederholungsklammern

`|>` markiert nur den Beginn der ersten Klammer. Sie endet mit `:|`. Die zweite beginnt direkt danach ohne weiteres Zeichen, etwa in `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Nur wenn die zweite Klammer länger als einen Takt ist, braucht sie am Ende `>|` oder `>||`. Ein Haltebogen in die zweite Klammer (`~` auf ihrer ersten Note) setzt die Note vor `|>` fort.

### Gitarre

Die TAB-Zeile enthält die ganze Gitarrenstimme. Sie erzeugt Noten und Tabulatur und wird abgespielt. Schreibst du dieselben Akkorde noch einmal in eine Zeile mit `<g>`, erklingen sie doppelt. Im Griffbild bedeutet `-`, dass die Saite nicht angeschlagen wird. `x` bezeichnet einen gedämpften, perkussiven Anschlag. Schreibe den offenen D-Dur-Griff als `{--0232}`. Mit `{xx0232}` wären die beiden tiefen Saiten zu hören.

### Kurze Checkliste

1. Enthält die Einstellungszeile Tempo, Taktart und Tonart? Enden Molltonarten auf `m`?
2. Beginnt jede Notenzeile mit ihrem Systemkürzel? Stehen `<p>`, `<guitar>` und `<drum>` jeweils allein?
3. Stimmen alle Taktlängen und haben alle Stimmen einer Akkolade gleich viele Takte?
4. Verwenden Bass und linke Hand `8` oder `88`? Bleiben die Stimmen in ihrer Lage und Reihenfolge?
5. Stehen in natürlichem Moll `3b`, `6b` und `7b` und nur beim Leitton `7`?
6. Passt der Liedtext in jedem Takt zu den Noten?
7. Hast du alle alten Schreibweisen aus Abschnitt 14 vermieden?

---

TonalScript-Grammatik © 2026 TonalScript-Projekt. Dieses Dokument steht unter [Creative Commons Namensnennung 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Du darfst es mit Namensnennung weitergeben und bearbeiten, auch zu kommerziellen Zwecken. Die Namen „TonalScript“ und „TonalPad“ fallen nicht unter diese Lizenz.
