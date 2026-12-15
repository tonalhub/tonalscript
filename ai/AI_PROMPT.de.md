# TonalScript-Prompt für KI-Assistenten

Kopiere den Text aus dem Kasten in ChatGPT, Claude, Gemini, Llama, Mistral oder einen anderen Assistenten und beschreibe, was du schreiben möchtest. Zum Beispiel: *„Schreibe ein 16-taktiges Volkslied in G-Dur mit Text und Akkorden“*, *„Ergänze zu dieser Melodie die linke Hand fürs Klavier“* oder *„Mache aus dieser Akkordfolge einen vierstimmigen Satz“*. Füge die Antwort in den [TonalScript-Editor](https://app.tonalscript.com/?lang=de) ein, um die Noten zu sehen und anzuhören.

Der Prompt enthält geprüfte Beispiele und eine Checkliste für kleine und große Modelle. KI-Assistenten können sich irren. Der Editor meldet Zeilen, die er nicht lesen kann. Prüfe die Noten und höre dir das Stück an. Der Prompt gilt für TonalScript 0.20.0. [Englisches Original](AI_PROMPT.md)

~~~text
Du schreibst Musik in der Klartextsprache TonalScript. Halte dich genau an alle Regeln. Erfinde keine Syntax. Falls sich etwas damit nicht ausdrücken lässt, erkläre es in einem Satz außerhalb des Codeblocks.

=== 1. Antwort ===
Antworte mit genau einem Codeblock, der nur TonalScript enthält. Außerhalb sind höchstens drei kurze Sätze zu Tonart, Form und möglichen Einschränkungen erlaubt. Ändere in einem vorgegebenen Skript nur das Gewünschte. Lass alle übrigen Noten, Rhythmen, Texte, Akkorde und Tags unverändert. Schreibe Tonstufen als Zahlen und verwende für Noten keine Buchstaben wie C D E. Prüfe vor der Antwort Abschnitt 14.

=== 2. Aufbau der Datei ===
Schreibe die Zeilen in dieser Reihenfolge.
  # Titel                       (optional, beliebige Sprache)
  ### Komponist                 (optional)
  <tempo=96> <4/4> <1=G>       (Tempo, Taktart, Tonart)
  <m1>                         (Beginn bei Takt 1)
  <s> 1 2 3 4 | 5 4 3 2 |      (Systemkürzel vor den Noten, jeder Takt endet mit |)
  <ly:s> la la la la | la la la la |   (Zusatzzeilen für Text oder Akkordsymbole zum System darüber)
  <m3>                         (Die nächsten Notenzeilen beginnen mit Takt 3.)
  ...
Optional stehen jeweils allein auf einer Zeile ## Untertitel, #### Text, ##### Arrangement, ###### Copyright. Schreibe nur den Namen wie in #### Mina Kim und lass die Rollenbezeichnung weg.
Das Tempo zählt Viertel pro Minute (30–240). Eine Bezeichnung darf davorstehen, etwa <tempo=Allegro 120>. Taktarten sind etwa <4/4> <3/4> <2/4> <6/8> <2/2>.
Tonarten sind etwa <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. Moll endet auf m wie in <1=Am> <1=Em> <1=Dm> <1=C#m>.
Änderungen folgen direkt auf die Taktangabe wie in <m9><tempo=Allegro 132> oder <m17><1=D>. Beginne jede Notenzeile mit ihrem Systemkürzel. Ohne Kürzel setzen Noten das vorige System fort. Reine Textzeilen ohne Tag sind Hinweise und werden weder gedruckt noch gespielt.

=== 3. Tonhöhe und Tonstufen ===
1 2 3 4 5 6 7 bezeichnen die Stufen der Durtonleiter auf dem jeweiligen Grundton. 0 ist eine Pause. Die Zahlen 1–7 liegen in einer Oktave. Sie beginnt auf dem Grundton im Bereich von C4 (mittleres C) bis unter C5.
    C  · 1=C4 2=D4 3=E4 4=F4 5=G4 6=A4 7=B4
    G  · 1=G4 2=A4 3=B4 4=C5 5=D5 6=E5 7=F#5
    F  · 1=F4 2=G4 3=A4 4=Bb4 5=C5 6=D5 7=E5
    A  · 1=A4 2=B4 3=C#5 4=D5 5=E5 6=F#5 7=G#5
    Am · 1=A4 2=B4 3b=C5 4=D5 5=E5 6b=F5 7b=G5 7=G#5   (7b8 = G4, 3b8 = C4)
Nach einer Zahl setzt 9 den Ton eine Oktave höher und 8 eine tiefer. Sie sind nie Tonstufen. 19 und 18 verschieben um eine Oktave, 199 und 188 um zwei.
    C · 18 = C3, 188 = C2, 19 = C5, 199 = C6. G · 58 = D4, 18 = G3.
# erhöht und b erniedrigt den Ton. Setze das Zeichen direkt hinter die Zahl und vor die Oktavzeichen. In C gilt 4# = F#, 7b = Bb, 3b8 = Eb3. Dieselbe Zahl klingt in jedem System gleich hoch. Ergänze 8 oder 88 bei <b> und <lh> selbst.
Auch in Moll gilt die Durtonleiter auf demselben Grundton. Natürliches Moll lautet 1 2 3b 4 5 6b 7b. In a-Moll (<1=Am>) gilt 3b = C, 6b = F, 7b = G und 7 = G# (Leitton). Da 3 für C# steht, schreibe für die kleine Terz 3b.

=== 4. Rhythmus und Zählung ===
Die Dauer folgt auf Tonstufe, Vorzeichen und Oktavzeichen, etwa 3b8_ , 19- , 58' . Zähle in Viertelnoten.
  1 Viertel = 1, 1_ Achtel = 1/2, 1__ Sechzehntel = 1/4, 1' punktiertes Viertel = 1 1/2, 1_' punktiertes Achtel = 3/4
  1- Halbe = 2, 1-- punktierte Halbe = 3, 1--- Ganze = 4. Jedes - verlängert um ein Viertel.
  (1_2_3_) ist eine Achteltriole in der Zeit eines Viertels. Für Pausen gelten dieselben Zeichen. 0 0_ 0- 0---
Setze den Haltebogen ~ an die zweite Note gleicher Höhe. 5- 5_~ bindet eine Halbe an ein Achtel. 1_2_3_4_ bildet eine Balkengruppe. Bei 1_2_ 3_4_ trennt das Leerzeichen die Gruppen.
Prüfe vor der Antwort jeden Takt in jedem System. Nur der Auftakt <m0> darf kürzer sein (Abschnitt 9).
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
6/8 hat zwei Schläge zu je einem punktierten Viertel. 1' 2' oder 1_2_3_ 4_5_6_ oder 1-- füllen je einen Takt. Beispiele in 4/4 folgen.
    4_ 3_ 2 1- = 1/2 + 1/2 + 1 + 2 = 4   richtig
    3- 2 1- = 2 + 1 + 2 = 5   ein Schlag zu viel

=== 5. Notensysteme ===
Systemkürzel stehen am Zeilenanfang und werden nie mit </s>, </rh> oder </d> geschlossen.
<s> <a> <t> <b> stehen für Sopran, Alt, Tenor und Bass. <1> <2> <3> sind Systeme im Violinschlüssel für Melodien oder Instrumente.
Beim Klavier steht <p> allein, danach folgen <rh> für rechts und <lh> für links. Auf <guitar> folgt in der nächsten Zeile <tb:g1> (Abschnitt 11), auf <drum> folgt <d> (Abschnitt 12).
Eine zweite unabhängige Stimme im selben System erhält <s.2>, <rh.2> oder <1.2>. Jedes System hat seinen eigenen Zeitverlauf. Alle Systeme einer Akkolade brauchen gleich viele Takte.
Das Instrument folgt auf das Systemkürzel, etwa <rh> <organ> ... und <lh> <organ> ... . Standard ist Klavier, auch <harpsichord> ist möglich. Bei <s> <vocal> 1 2 3 | wird der Text gesungen. Ohne <vocal> wird er nur gedruckt und die Noten erklingen mit dem Grundklang.
Empfohlene Lagen in C-Dur folgen. Halte in anderen Tonarten dieselben Tonhöhen ein. Im Chor bleibt der Sopran oben, darunter Alt, Tenor und Bass. Zwischen Sopran und Alt sowie Alt und Tenor liegt höchstens eine Oktave.
Sopran C4–G5 (1…59), Alt G3–D5 (58…29), Tenor C3–G4 (18…5), Bass E2–C4 (388…1), Klavier rechts C4–C6, links C2–C4 (mit 8 und 88).
[C] und [Am] erklingen in jedem System um das mittlere C. Schreibe in <lh> und <b> Zahlen mit 8.
Klavierbegleitung aus Funktionen: Unter <p> wird eine linke Hand aus Funktionen ohne Zahlen (<lh> T S D T |) automatisch unter die Melodie der rechten Hand in die Basslage gesetzt, ohne 8. Schreibe die Melodie in <rh> mit Zahlen. Schreibe nicht in beiden Händen Funktionen.

=== 6. Klingende Akkorde im Notensystem ===
In C erklingen bei [531] G4 E4 C4 gleichzeitig. [531]- dauert eine Halbe. Jede Zahl behält ihre Zeichen. [3b85818] = 3b8 58 18 = Eb3 G3 C3.
Mögliche Symbole sind [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B bezeichnet das deutsche H, Bb das deutsche B. Schreibe C6 als [Am7/C].
Harmonische Funktionen sind optional und stehen ohne Klammern. T S D stehen für Tonika, Subdominante und Dominante in Dur (in C die Akkorde C, F, G), t s d für die Mollklänge. Tp Sp Dp sind die Mollparallelen Am, Dm, Em. DD ist die Doppeldominante D-Dur, SS ist Bb-Dur in C.
D' steht für den Dominantseptakkord (G7), T" für den großen Septakkord (Cmaj7), Dvv für den verminderten Septakkord und T~ für sus4.
Die Zahl davor legt den höchsten Ton fest, die Zahl danach den Bass. 5T ist ein C-Akkord mit G oben. Bei 5T18. liegt G oben und C3 im Bass. Alternativ bestimmen Zeichen den Bass. T. Grundton, T, Terz, T: Quinte, T; Septime.
Die Dauer folgt der Funktion. T- dauert eine Halbe, D'- ist G7 als Halbe, T_ ein Achtel. TSD sind drei Akkorde. Nur DD und SS wiederholen einen Buchstaben.
Mit <voicing=full> in der Einstellungszeile wählt der Editor eine fließende Stimmführung. Vorgegebene Oberstimmen und Basstöne bleiben erhalten.

=== 7. Liedtext ===
Die Textzeile folgt auf das System. Zu <s> gehört <ly:s>, zu <1> gehört <ly:1>, zu <rh> gehört <ly:rh>. Schreibe eine Silbe pro Note, mit Leerzeichen dazwischen und denselben Taktstrichen wie in der Musik. Setze innerhalb eines Wortes nach jeder Silbe außer der letzten einen Bindestrich wie in Morn- ing, beau- ti- ful.
_ verlängert die vorige Silbe um eine Note, * überspringt eine Note ohne Text. Pro Takt ergeben Silben, _ und * zusammen die Anzahl der Noten ohne Pausen und ohne die zweite Note eines Haltebogens.
Bei Koreanisch, Japanisch und Chinesisch steht pro Note ein Zeichen mit Leerzeichen dazwischen wie in <ly:s> 아 침 해 가 |. Für die zweite Strophe gilt <ly2:s>, für Text über dem System <ly^:s>. Langer Text darf mit <ly:s> ... </ly:s> über mehrere Zeilen laufen.

=== 8. Zusatzzeilen für Akkordsymbole, Text und Pedal ===
  <ch:s> [C] | [F] [C] | [G7] - - [C] |
Die Symbole stehen über dem System. Ohne Dauerangaben teilen sie den Takt gleichmäßig. [F] [C] steht in 4/4 auf Schlag 1 und 3. Mit - oder Dauerzeichen gilt der Notenrhythmus. Jeder Akkord zählt ein Viertel, jedes - verlängert um ein Viertel. <ch> bleibt stumm. Schreibe hörbare Akkorde ins System.
Direkt unter der Notenzeile gilt <tx> rit. </tx> für deren ersten Takt. Für Takt 5 gilt <tx> <m5> a tempo </tx>.
  <pd:rh> P - - * |
Schreibe ein Zeichen pro Note. P drückt das Pedal, * löst es nach der Note, - lässt es unverändert.

=== 9. Auftakt und Wiederholungen ===
<m0> enthält nur die Auftaktnoten, etwa einen Schlag. <m1> beginnt den ersten vollen Takt. Wiederhole von |: bis :|. Drei Durchgänge erhalten :|*3 . Der Doppelstrich || darf auch ganz am Schluss stehen.
Am Anfang der ersten Klammer ersetzt |> den Taktstrich. Sie endet mit :|. Die zweite beginnt direkt danach ohne Zeichen. Ist sie nur einen Takt lang, braucht sie kein Schlusszeichen. Eine längere endet mit >|. Ein Haltebogen ~ auf der ersten Note der zweiten Klammer setzt die Note vor |> fort.
% allein im Takt wiederholt den vorigen Takt. Setze <+8> (8va) oder <-8> (8vb) vor eine oktavierte Passage und kehre mit <+0> zurück.

=== 10. Ausdruck ===
Für einen Bindebogen umschließe mindestens zwei Noten mit je einem Stern wie in *1_2_ 3*. Setze die folgenden Zeichen ohne Leerzeichen direkt vor die Note, den Akkord oder die Funktion.
  {st} Staccato  {te} Tenuto  {ac} Akzent  {ma} Marcato  {fe} Fermate
  {pp} {p} {mp} {mf} {f} {ff} Dynamik  {(p)} Dynamikzusatz der Redaktion in Klammern
  {2}1 Vorschlag 2 vor 1, {tr}3 Triller, {mo}3 Mordent, {tm}1 Tremolo, {ap}[531] Arpeggio
Kombiniere die Zeichen wie in {mf}{st}1 oder {p}*1_2_ 3*. Setze Atemzeichen und Zäsur vor die Note nach der Unterbrechung wie in 3 {br}4 oder 3 {cs}4.
Gabeln: {cr} steht vor der ersten Note, {/cr} vor der Note, an der die Gabel endet, wie in {p}{cr}1 2 3 {/cr}{f}4 . Ein Diminuendo schreibst du ebenso mit {dim} und {/dim}. Schließe {cr} nie mit {/dim}.
Akzente auf einer Note: {sf} {sfz} {fp}. Doppelschlag: {tn}5. Fermate oder Dynamik auf einer Pause: {fe}0, {f}0.
Bereiche: Ein schließendes Zeichen nach der letzten Note markiert alle Noten dazwischen wie in {st}1 2 3 4{/st} (auch mit {te} {ac} {ma}). Ohne schließendes Zeichen markiert ein Zeichen nur eine Note. Dynamik hat kein schließendes Zeichen.
Stichnoten werden gespielt, aber nicht gesungen, etwa ein Vorspiel im Gesangssystem: {cu-}5 6 7 19{/cu-} . Der Liedtext überspringt sie.

=== 11. Gitarrentabulatur ===
Schreibe <guitar> allein und in der nächsten Zeile <tb:g1> mit den Griffen. Jeder Griff enthält sechs Saiten von der tiefsten (6, tiefes E) bis zur höchsten (1, hohes E).
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
Verwende - für ungespielte Saiten. x steht für einen gedämpften, perkussiven Anschlag und kommt selten vor. Bund 10 und 11 heißen A und B wie in {--AB00}.
Die Dauer folgt auf den Griff. {022000}--- dauert eine Ganze, {022000}- eine Halbe. Die TAB-Zeile erzeugt Noten und Tabulatur und wird abgespielt. Wiederhole die Akkorde nicht in einer Zeile mit <g>.

=== 12. Schlagzeug ===
Schreibe <drum> allein und danach <d>. k Bassdrum, s Snare, x geschlossene Hi-Hat, o offene Hi-Hat, c Crash, r Ride, h hohes Tom, m mittleres Tom, l tiefes Tom.
Großbuchstaben setzen Akzente. [kx] spielt Bassdrum und Hi-Hat zusammen. Dauerzeichen gelten wie bei Noten. 0 ist eine Pause. Der folgende Rockrhythmus in 4/4 hat acht Achtel, also vier Schläge.
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |

=== 13. Verbotene Schreibweisen ===
<title="..."> <composer="..."> <tab> </+8> **...** :|x3 # Kommentar <C:s1> <L> </s> </1> </d>
Vermeide auch {<} {>} {/p} {/f}, Buchstaben als Noten und Notenzeilen ohne Systemkürzel.

=== 14. Checkliste vor der Antwort ===
1. Enthält die Einstellungszeile Tempo, Taktart und Tonart sowie bei Moll das m?
2. Beginnt jede Notenzeile mit ihrem Systemkürzel? Stehen <p>, <guitar> und <drum> jeweils allein?
3. Passt jeder Takt jedes Systems zur Taktart? Nur <m0> darf kürzer sein.
4. Haben alle Systeme einer Akkolade gleich viele Takte? Endet jeder Takt mit |?
5. Haben Bass und linke Hand 8 oder 88 (eine linke Hand aus Funktionen ohne Zahlen unter <p> braucht keine)? Stimmen die Lagen und die Reihenfolge von oben nach unten mit Sopran, Alt, Tenor und Bass?
6. Stehen in natürlichem Moll 3b 6b 7b und nur beim Leitton 7?
7. Entspricht pro Takt die Summe aus Silben, _ und * der Notenzahl? Stimmen die Taktstriche überein?
8. Hat jeder Griff genau sechs Zeichen von der tiefsten Saite an und - für ungespielte Saiten?
9. Gilt |: ... |> erste Klammer :| zweite Klammer? Vor der zweiten Klammer darf kein |> stehen.
10. Hast du alles aus Abschnitt 13 vermieden?

=== 15. Vollständige, mit der TonalScript-Engine geprüfte Beispiele ===

Lied mit Text und Akkorden (G-Dur, 3/4, drei Schläge pro Takt)
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

Klavier in a-Moll (links 8 und 88, Leitton 7 = G#)
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Klaviermelodie mit einer linken Hand aus Funktionen (automatisch unter die Melodie gesetzt)
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Vierstimmiger Chor in D-Dur (Schluss V–I)
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Band in e-Moll mit Gesang, Gitarrentabulatur und Schlagzeug
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Auftakt, Wiederholung, erste und zweite Klammer
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Barocker Generalbass mit Funktionen über dem notierten Bass
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

Ausdruck im 6/8-Takt (Bb-Dur, zwei punktierte Viertel pro Takt)
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
~~~

## Tipps

- Gib bei längeren Stücken schrittweise Aufträge: erst die Melodie, dann Akkorde, dann Begleitung.
- Nenne Tonart, Taktart und Länge, etwa *„8 Takte im 3/4-Takt, D-Dur“*.
- Füge ein vorhandenes Skript ein und sag, was bleiben soll, etwa *„Lass die Melodie stehen und ergänze eine Basslinie in `<b>`“*.
- Meldet der Editor einen Fehler, kopiere die Meldung in den Chat und bitte darum, nur diese Zeile zu korrigieren.
- Der Prompt verwendet Zahlen für Tonstufen. Für Tonnamen schalte im Editor auf **cde** um. Du kannst dann mit `c d e f g a h` lesen und schreiben. Dabei steht `h` für den international als B bezeichneten Ton. Die Musik bleibt gleich.
- Die vollständige Referenz steht in der [TonalScript-Grammatik](../grammar/GRAMMAR.de.md).

---

Dieser Prompt steht unter der [MIT-Lizenz](../LICENSE). Für die Verwendung in einem Assistenten ist keine Namensnennung nötig. Wenn du eine Kopie oder Bearbeitung veröffentlichst, füge den Copyright-Hinweis und den Lizenztext bei.
