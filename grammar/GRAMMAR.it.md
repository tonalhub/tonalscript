# Grammatica di TonalScript

TonalScript scrive la musica come testo semplice: melodia, ritmo, armonia, testi, schemi di accordi, chitarra TAB e batteria. Un file TonalScript è leggibile in qualsiasi editor di testo, può essere scritto a mano o da un assistente AI e si apre nello [editor di TonalScript](https://app.tonalscript.com) come notazione e suono.

Questa guida descrive la **grammatica 1.0** di TonalScript 0.20 (dicembre 2026). Tutti gli esempi completi in blocchi `tonalscript` sono stati verificati con il motore di TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Indice: [Documento](#1-document) · [Altezza delle note](#2-pitch) · [Ritmo](#3-rhythm) · [Accordi e armonia](#4-chords-and-harmony) · [Righi e voci sovrapposte](#5-staves-and-layers) · [Testo cantato, sigle degli accordi e testo in partitura](#6-lyrics-chord-charts-and-score-text) · [Forma e ripetizioni](#7-form-and-repeats) · [Segni di ottava](#8-octave-signs) · [Articolazione ed espressione](#9-articulation-and-expression) · [Batteria e percussioni](#10-drums-and-percussion) · [Intavolatura per chitarra](#11-guitar-tab) · [Opzioni del documento](#12-document-options) · [Notazione digitata e visualizzata](#13-typed-and-displayed-forms) · [Grafie obsolete](#14-retired-spellings) · [Scrivere uno script corretto](#15-writing-a-correct-script)

<a id="1-document"></a>

## 1. Documento

Un documento è una sequenza di righe. I tag sono scritti tra parentesi angolari: `<tempo=84>`, `<s>`, `<ly>`.

| Linea | Significato |
| --- | --- |
| `# Title` | Titolo. `## Subtitle`, `### Composer`, `#### Lyricist`, `##### Arranger` e `###### Copyright` funzionano allo stesso modo: scrivi solo il nome, un livello per riga. Conta la prima riga di ogni livello. |
| `<tempo=84> <4/4> <1=C>` | Impostazioni: tempo di nota da un quarto, indicazione del tempo e tonalità. |
| `<m1>` | Inizia la misura 1 e un nuovo sistema di righi musicali. `<m2>`, `<m3>` … avvia le misure successive. |
| `<s> 1 2 3 5 \|` | Una linea musicale: un'etichetta del rigo musicale, poi le note. |
| qualsiasi altra riga di parole | Testo semplice. Non viene mai riprodotto e non appare nella partitura. |

Una riga di note senza tag continua il rigo musicale scritto sopra di essa (rigo musicale 1 se non ce n'è), anche dopo una riga vuota. Inizia ogni riga musicale con il tag del rigo musicale e mantieni le note fuori dai paragrafi in prosa.

### Impostazioni

- Tempo `<tempo=84>` : semiminime al minuto, 30–240. Le parole tempo possono stare prima del numero o da sole: `<tempo=Allegro 120>` stampa in grassetto *Allegro* con ♩ = 120, e `<tempo=Andante mosso>` stampa le parole e mantiene il tempo già in corso ( 60 quando apre il pezzo). Le parole iniziano con una lettera; un numero finale è sempre il tempo, quindi scrivi "Tempo I", non "Tempo 1".
- Indicazione del tempo  `<3/4>`, `<6/8>`: numeratore 1–16, denominatore 2, 4, 8 o 16.
- Tonalità  `<1=C>`, `<1=F#>`, `<1=Bb>` ; la tonalità minore termina in `m`: `<1=Am>`, `<1=C#m>`.

Un'impostazione inserita dopo un tag di misura cambia da quella misura in poi, per tutti i righi musicali: `<m5><tempo=90><3/4><1=G>`. Dopo una riga vuota e con una riga di rigo musicale proprio sotto di essa, anche tale riga inizia il passaggio in quella misura, come una riga `<m5>` nuda: una riga di voce o testo scritta per prima lì, come `<s.2>`, inizia nella misura 5. Tra le righe di un passaggio cambia solo l'ambientazione.

### Anacrusi

`<m0>` è una misura anacrusi con la sua lunghezza effettiva. `<m1>` lo segue.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

<a id="2-pitch"></a>

## 2. Altezza delle note

### Gradi della tonalità

`1` – `7` sono i gradi della scala maggiore sulla nota tonica della tonalità musicale, `0` è una pausa. In C, `1` è C4 (C centrale).

| Scrivi | Significato |
| --- | --- |
| `1 2 3 4 5 6 7` | Nel C: C D E F G A B |
| `19` / `18` | Un'ottava su/giù. `199` è due ottave sopra. Annullamento contrassegni opposti: `198` = `1`. |
| `4#` / `7b` | Un semitono su/giù. Sono ammessi `##` e `bb`. |
| `0` | Riposo |

Lo stesso numero significa la stessa altezza musicale ovunque appaia: in una melodia, come nota alta di un accordo o come suo basso.

Nelle tonalità minori i numeri indicano ancora i gradi della scala maggiore con la stessa tonica. La scala minore naturale si scrive `1 2 3b 4 5 6b 7b`. In A minore `3` è C♯ e `3b` è C. Nessun grado viene abbassato automaticamente.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Lettere: nomi delle note

L'editor può mostrare e modificare la stessa musica con nomi di note anziché numeri (vista cde ). Le lettere sono `c d e f g a h`; `h` è B e `hb` è B♭, come in tedesco e in gran parte dell'Europa. Le lettere nude seguono la firma della tonalità musicale: in A maggiore, `a h c d e f g` è A B C♯ D E F♯ G♯. Scrivi `♮` per un naturale, `#` e `b` per un diesis o un bemolle assoluto. I segni di ottava `9` / `8` e ogni segno di ritmo funzionano come con i numeri.

I numeri sono la forma memorizzata di un file TonalScript; l'editor traduce tra le due visualizzazioni e il passaggio non cambia mai la musica. Scegli quello che leggi più facilmente sullo schermo, ma scrivi i file, e AI risponde, in numeri: un file di testo semplice scritto in lettere non viene riprodotto (uno `d` nudo verrebbe letto anche come accordo d). I tasti delle lettere TAB come `{-dcaba}` sono l'eccezione e leggono lo stesso in un file.

<a id="3-rhythm"></a>

## 3. Ritmo

Una nota priva di segni di durata vale una semiminima. Scrivi i segni di durata dopo l’altezza.

| Scrivi | Significato |
| --- | --- |
| `1` | Nota da un quarto |
| `1_` `1__` `1___` | Ottavo, sedicesimo, 32esimo. Ogni `_` dimezza il valore. |
| `1'` | Punteggiato: `1'` è un quarto puntato, `1_'` un ottavo puntato. |
| `1-` `1--` `1---` | Ogni `-` aggiunge un quarto: metà, metà tratteggiata, intero. |
| `1_ 1_~` | Legatura di valore: Scrivi `~` sulla seconda nota, della stessa altezza. |
| `(1_2_3_)` | Terzina: tre note uguali nel tempo di due. |
| `0` `0_` `0-` | I resti prendono gli stessi segni. |
| `\|` | linee di misura. `\|\|` è una doppia misura. |

Brevi note scritte insieme condividono una trave: `1_2_3_4_`. Uno spazio inizia un nuovo gruppo di travi: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Accordi e armonia

### Note insieme

Le note tra parentesi suonano insieme, scritte dall'alto verso il basso o in qualsiasi ordine: `[531]` è G E C in C. La parentesi prende i segni del ritmo dopo di essa: `[531]-` è una minima.

### Simboli degli accordi in un rigo musicale

Una lettera maiuscola dopo `[` è un simbolo di accordo che suona: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Utilizza radici internazionali (B è B naturale, Bb è B♭). Le lettere minuscole tra parentesi sono note letterali solo nella vista cde dell'editor; in un file scriveteli come numeri (`[531]`). L'accordo maggiore A con una sesta aggiunta è scritto come settima minore sullo stesso basso, `[Am7/C]`, non `[C6]`. Sono accettate ortografie comuni come `CM7`, `C^7`, `Cmin7`, `Cø7` e `C°7`.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funzioni armoniche

Una funzione nomina un accordo in base al suo ruolo nella tonalità. La maiuscola è maggiore, la minuscola minore.

| Scrivi | Nella maggiore C |
| --- | --- |
| `T` `S` `D` | Tonico C, sottodominante F, dominante G (maggiore) |
| `t` `s` `d` | C minore, F minore, G minore |
| `DD` / `SS` | Dominante della dominante ( D maggiore) / sottodominante della sottodominante ( B♭ maggiore) |
| `Tp` `Sp` `Dp` | Accordi minori relativi: A minore, D minore, E minore |
| `TP` | A maggiore |
| `Tg` `Dg` | Accordi controrelativi: E minore, B minore |
| `N` / `n` | Un semitono sopra: D♭ maggiore / D♭ minore |
| `Dv` | Diminuito: B D F |
| `Dvv` | Settima diminuita: B D F A♭. `DV` è lo stesso accordo. |

Come ogni lettera dopo la prima muove l'accordo:

| Lettera | Da un accordo maggiore | Da un accordo minore |
| --- | --- | --- |
| `p` / `P` | Abbassa la fondamentale di una terza minore | Alza la fondamentale di una terza minore |
| `g` / `G` | Alza la fondamentale di una terza maggiore | Abbassa la fondamentale di una terza maggiore |
| `N` / `n` | Alza la fondamentale di un semitono | Alza la fondamentale di un semitono |
| `v` | Alza la fondamentale di una terza maggiore e forma un accordo diminuito | Mantieni la fondamentale e forma un accordo diminuito |
| `v` dopo `v` | aggiunge la settima diminuita |  |

Una lettera maiuscola dà un accordo maggiore, una minuscola un accordo minore. Regole:

- Un percorso ha al massimo tre lettere, senza contare `v`.
- Solo `DD` e `SS` ripetono una lettera. Un altro `T`, `S` o `D` inizia un nuovo accordo: `TSD` è composto da tre accordi, `T S D`.
- Le lettere di relazione non si ripetono: `Tpp` non è un accordo.
- Il ritmo viene dopo il percorso: `T_` è un accordo di crome, `T_S_D_` tre accordi di crome.

Colore e settime , scritto dopo il percorso:

| Scrivi | Accordo su C |
| --- | --- |
| `T'` / `T"` | Accordo di settima C E G B♭ ( C7 ) / settima maggiore C E G B ( Cmaj7 ) |
| `T~` | Quarta sospensione C F G |
| `T9` | Secondo sospeso C D G |
| `T99` | C E G♯ potenziato |
| `T8` / `T88` | Elimina la voce 2 / elimina 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–Funzione–Basso ( SFB )

Un numero prima della funzione è la nota di testa  ; l'accordo è costruito sotto di esso. Un numero dopo la funzione indica il basso  . Una figura alla fine sceglie un'inversione invece di scrivere il basso.

| Scrivi | Risultato: C |
| --- | --- |
| `5T` | C principale con G in alto: G E C |
| `19T` | C5 in alto: C5 G4 E4 |
| `5T1.` | G in alto, C4 scritto in basso |
| `19T18.` | C5 G4 E4 sopra C3 |
| `T.` `T,` `T:` `T;` | Basso sulla fondamentale, terza, quinta, settima |
| `T/` `T\` | Basso sulla seconda, la quarta |

Una figura pone il suo basso nel registro più vicino sotto l'accordo. Un accordo ha al massimo quattro note sonore.

Una nota superiore fuori dalla triade semplice lo completa: `4T` è una quarta sospesa ( C F G ), `7T` aggiunge la settima maggiore, `6T` suona l'accordo su 6 ( A minore, scritto `6Tp` ) e `2T` mantiene la terza come nona aggiunta ( C E G D ). Vincono i voti espliciti: `2T9` è un secondo sospeso.

L'armonia dura quanto la prima nota alta, altrimenti la prima nota bassa, altrimenti il ritmo proprio della funzione (per impostazione predefinita un quarto).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Righi e voci sovrapposte

| Etichetta | pentagramma musicale |
| --- | --- |
| `<1>` `<2>` `<3>` | Righi musicali generali, chiave di violino, in ordine numerico |
| `<s>` `<a>` `<t>` `<b>` | Soprano, contralto, tenore (alti 8vb), basso |
| `<p>` poi `<rh>` e `<lh>` | Rigo musicale per pianoforte a coda con la mano destra e sinistra |
| `<g>` | Rigo musicale per chitarra con TAB |
| `<d>` / `<r>` | Kit di batteria/percussioni a una riga |

Un numero dopo la lettera nomina un altro rigo musicale di quel tipo ( `<s2>`, `<rh2>` ). Un punto aggiunge uno strato indipendente (voce) sullo stesso rigo musicale: `<s.2>`, `<rh.2>`. I tag degli strumenti sulla propria linea scelgono il suono: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` e altri.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Strati continui

Un livello può prendere i suoi bassi da un altro livello: scrivi `bass=` e il nome del livello nel tag del livello. Ogni funzione scritta senza nota superiore, basso o figura si trova quindi sopra la nota che suona in quello strato di basso quando inizia, e quella nota di basso sceglie l'inversione (fondamentale, terza, quinta o settima; qualsiasi altra nota mantiene la posizione fondamentale). Il layer riproduce tre voci superiori in posizione ravvicinata da F3 in su; solo il bassista suona il basso.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Qui il secondo `T` si trova sopra E3 e diventa `T,`. Uno `D` sopra il settimo ( F sotto G ) legge V⁴₂. Le funzioni con numeri scritti o una cifra li mantengono esattamente. Scrivi `bass=` una volta; le linee successive potrebbero utilizzare il semplice `<rh.2>`. Lo Smart voicing (`<voicing=full>`) sceglie comunque tra i voicing su quel basso. Con Smart voicing e `<doubling=omit>` le voci superiori non ripetono la classe di altezza musicale della nota bassa, quindi non si muovono mai in ottave con il basso: una triade mantiene i suoi altri due toni (su una fondamentale di basso, terza e quinta). `<fifth=omit>` poi abbassa la quinta solo dove rimangono due toni superiori, come in un accordo di settima (terza e settima).

Le etichette degli accordi seguono ovunque la stessa regola: quando il basso di un altro rigo musicale è il settimo di un accordo scritto, l'analisi legge l'accordo di settima. Ciò vale anche quando la voce Smart tralascia la quinta dell'accordo.

### Strati superiori e abbinamento delle mani al pianoforte

Uno strato superiore è lo specchio di uno strato continuo: scrivi `top=` e il nome di uno strato. Ogni funzione scritta senza la propria nota superiore si trova quindi sotto la nota che suona in quello strato quando inizia. Il livello con nome suona quella nota superiore; lo strato superiore suona un accordo che una mano può raggiungere sotto di esso: il basso nella gamma dei bassi (circa E2 – D3) e due note interne vicine sopra il basso, tutte sotto la nota più alta. Una funzione senza figura è nella posizione radice; le cifre e i numeri di basso scritti scelgono ancora il basso. Una nota alta che non sia un tono dell'accordo (una nota di passaggio) imposta solo il registro. Dove poggia lo strato con nome, l'accordo rimane basso e suona da solo ogni tono dell'accordo. Un livello accetta `bass=` o `top=`.

In un rigo musicale per pianoforte a coda (`<p>`) le due mani si accoppiano senza alcun attributo. Una semplice funzione in `<lh>` sta sotto la nota della mano destra esattamente come in `top=`, e una semplice funzione in `<rh>` sta sopra la nota della mano sinistra esattamente come in `bass=`. Gli strati si accoppiano per numero (`<rh.2>` con `<lh.2>`). Dove entrambe le mani scrivono funzioni, niente si accoppia. Le note alte scritte, i bassi scritti e gli accordi tra parentesi rimangono esattamente come scritti. Scrivi `top=` o `bass=` per un altro livello o per parti di organo, clavicembalo e coro, che non si accoppiano mai automaticamente.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Qui la mano sinistra suona G2 D3 G3 sotto B4, C3 E3 G3 sotto A4, D3 F♯3 A3 sotto G4 e G2 D3 B3 sotto F♯4, che è una nota di passaggio: l'accordo rimane una tonica semplice.

Ogni rigo musicale mantiene la propria sequenza temporale. I tag di misura allineano i righi musicali: scrivi `<m2>` prima della seconda misura di ciascun rigo musicale, o metti una linea `<m2>` indipendente prima dei righi musicali di quel sistema.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Testo cantato, sigle degli accordi e testo in partitura

Le righe di dati seguono il rigo musicale a cui appartengono. Un target dopo `:` nomina esplicitamente il rigo musicale.

| Riga | Significato |
| --- | --- |
| `<ly> …` | Testo, una sillaba per nota. `<ly:s>` si rivolge al soprano, `<ly2:s>` è il verso 2. `<ly^:s>` stampa la riga sopra il rigo musicale. |
| `<ch> …` | Simboli degli accordi mostrati sopra il rigo musicale. Silenzioso. |
| `<fn> …` | Funzioni mostrate come numeri romani sotto il rigo musicale inferiore. Silenzioso. |
| `<tx> … </tx>` | Testo sulla partitura, su una riga. |
| `<pd> …` | Pedale di sostegno (piano) o lascia suonare (chitarra), un segno per nota. Dati silenziosi. |
| `<tb:g1> …` | Chitarra TAB per pentagramma `g1` (sezione 11 ). |

Testi . Separa le sillabe con spazi e mantiene le linee di misura della musica. Un trattino finale unisce una parola ( `Morn- ing` ), `_` estende la sillaba precedente sulla nota successiva e `*` salta una nota. Uno `^` dopo la strofa ( `<ly^:s>`, `<ly2^:s.2>` ) stampa quella riga sopra il rigo musicale, come per un assolo che condivide un rigo musicale con il coro.

Grafici di accordi. In una misura di soli accordi, gli accordi dividono la misura equamente: in 4/4, `[C] [G]` mette G sulla battuta 3. Con una presa, una pausa o un segno di ritmo nella misura, gli accordi usano il ritmo delle note: un accordo non segnato è un quarto, ogni `-` lo tiene un quarto in più e `0` è una pausa di un quarto, quindi `[C] - - [G]` mette G sul battito 4. `·` nasconde un accordo sul ritmo. Una riga `<ch>` è solo un'etichetta; per ascoltare gli accordi, scrivili in un pentagramma.

Funzioni in un grafico. `<fn> T | D' T |` etichette I, V⁷, I in C. In una riga `<fn>` `D` indica la dominante; in una riga `<ch>` `D` è l'accordo maggiore D. Una riga `<fn>` mantiene lo stesso ritmo di una riga di accordi: `<fn> T - - D |` mette I sulla battuta 1 e V sulla battuta 4 e `T_` o `D__` accorcia una funzione come su un rigo musicale. Le parentesi in una riga `<fn>` sono simboli di accordo letterali; scrivere funzioni nude.

Testo del punteggio. `<tx> rit. </tx>` sulla propria linea va sulla prima misura della linea musicale sopra; `<tx> <m5> a tempo </tx>` nomina la misura. All'interno di una linea musicale segna quel ritmo. Le voci dell'ensemble come "Tutti", "Solo", " S solo" o "Chor" sono scritte in grassetto, e le indicazioni dell'esecuzione come "cresc.", "dim.", "rit.", "poco a poco cresc." o "(cresc.)" in corsivo.

Pedale . Una riga `<pd>` contiene un segno per attacco di nota: `P` preme il pedale del forte su quella nota (scritto di nuovo mentre è abbassato, cambia il pedale), `*` lo rilascia dopo quella nota e `-` lo lascia così com'è. `|` può separare le misure. Su un pianoforte entrambe le mani condividono il pedale e viene stampato come Ped. parentesi; su un rigo musicale per chitarra la stessa riga fa risuonare le note. La riproduzione, l'esportazione MIDI e l'uscita MIDI seguono questo (CC64). Non cambia mai le note. Sull'organo, sul clavicembalo e su altre tastiere senza pedale di sostegno la fila viene mantenuta ma nascosta e silenziosa.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

Righe multilinea. Una riga di testo, accordo o pedale chiusa con il proprio tag e una barra può estendersi su più righe e leggersi come una riga: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. i tag del pentagramma musicale non si chiudono mai. Una riga TAB va a capo senza un tag di chiusura: una linea senza tag direttamente sotto di essa che inizia con una forma TAB continua la stessa riga (sezione 11 ).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Forma e ripetizioni

| Scrivi | Significato |
| --- | --- |
| `\|: … :\|` | Ripetere una volta (due passaggi) |
| `:\|*3` | Tre passaggi in tutto (2–16) |
| `\|>` … `:\|` | Primo finale. Il secondo finale segue il segno di ripetizione; `>\|` chiude un secondo finale più lungo, `>\|\|` con una parentesi chiusa. |
| `%` | Ripetere la misura precedente, da solo nella sua misura |
| `\|\|` | Doppia misura |
| `<m8><d.c. al fine>` | Salta ad una misura: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Sezione A dalla misura 1. `@[>ABBA]` imposta l'ordine di riproduzione. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

Una legatura di nota ( `~` ) sulla prima nota del secondo finale continua la nota scritta prima del primo finale, non l'ultima nota del primo finale. Qui entrambi i finali contengono lo C della seconda battuta:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Segni di ottava

`<+8>` suona la seguente musica di quel rigo musicale un'ottava più alta e disegna 8va; `<-8>` un'ottava più bassa con 8vb. `<+0>` ritorna al registro normale. I segnali si sostituiscono e non si impilano mai; non hanno cartellino di chiusura.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articolazione ed espressione

Una legatura di frase racchiude due o più note in singole stelle. Ogni altro segno è un prefisso di graffa scritto direttamente prima della nota, accordo o funzione che contrassegna. Stack di prefissi: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Scrivi | Significato |
| --- | --- |
| `*1_2_ 3*` | insulto di frase |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, accento, marcato, fermata |
| `{ppp}` … `{fff}` | Dinamica: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dinamica editoriale: suona come quella normale e stampa tra parentesi |
| `3 {br}4` | Segno del respiro dopo 3: scriverlo prima della nota che segue il respiro |
| `3 {cs}4` | Cesura dopo 3, scritta allo stesso modo |
| `{ap}[531]` | Accordo arpeggiato |
| `{2}1` `{32}1` | Note di grazia prima della nota |
| `{tr}3` | Trillare con il vicino superiore della scala; `{tr#}` / `{trb}` lo modificano |
| `{mo}` / `{mo/}` | Mordente superiore/inferiore |
| `{tm}` `{tm/}` `{tm//}` | Tremolo in trentaduesimi, ottavi, sedicesimi |
| `{tn}5` / `{tn/}5` | Girare/girare invertito; `{tn#}` / `{tnb}` alterano il vicino superiore |
| `{cr}1` … `{/cr}4` | Tornante crescente; `{/cr}` lo chiude prima della nota in cui si ferma |
| `{dim}1` … `{/dim}4` | Diminuendo il tornante, chiuso allo stesso modo |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Dinamica dell'accento su una nota; `{fp}` continua il pianoforte |
| `{fe}0` `{f}0` | Una corona o una dinamica su una pausa |
| `{ca}4` / `{(ca)}4` | Per gentile concessione accidentale, semplice o tra parentesi; il suono è invariato |
| `{f0}` … `{f5}` | Numero del dito (corda aperta 0 =); su un accordo una cifra per nota dal basso: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Numero di stringa cerchiato; `{f2}{s3}5` combina entrambi |
| `·` `·_` `·'` | Riposo invisibile: mantiene il tempo di un livello e non stampa nulla |

Gli accenti suonano più forti e le note staccate durano la metà. Una forcina termina anche prima della successiva dinamica o forcina della sua parte. Una dinamica risuona con la propria voce; una voce priva di dinamica propria segue i segni delle altre voci sul suo pentagramma. `<groove=swing>` o `<groove=inegal>` modifica l'esecuzione, non la notazione. Lo swing ritarda ogni nota che inizia su un'ottava fuori tempo, anche dopo una nota puntata, una legatura di valore o una pausa.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

Gamme . Una nota più vicina dopo l'ultima nota trasforma `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` o `{fe}` in un intervallo su ogni nota fino alla più vicina: `{st}1 2 3 4{/st}`. Un prefisso senza la propria chiusura contrassegna comunque una nota. Gli intervalli possono attraversare misure e impilarsi: `{st}{ac}1 2{/ac} 3{/st}`. Le dinamiche non hanno forma di intervallo, poiché una dinamica dura fino a quella successiva.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

Le note d'attacco vengono suonate ma non cantate, come un'introduzione scritta in un rigo musicale vocale. `{cu}`…`{/cu}` li stampa in formato normale e `{cu-}`…`{/cu-}` in formato piccolo. Suonano al piano, i Chimera non li cantano mai, e le righe dei testi li saltano, quindi i testi non hanno bisogno di `*` per loro. Laddove le note chiave si sovrappongono alle note cantate, scriverle in un altro livello ( `<s.2>` ).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` e `{cs}` appartengono alla nota precedente del rigo musicale e necessitano di una nota dopo di loro; non cambiano i tempi. Un passaggio del coro con parole di tempo, una dinamica editoriale, un respiro, una cesura e un testo sopra il rigo musicale:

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

## 10. Batteria e percussioni

`<d>` è un kit di batteria, `<r>` un rigo musicale di percussioni a una riga. Ogni strumento è una lettera; i numeri 1–9 digitano le stesse lettere.

| tonalità | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lettera | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Suono | calciare | rullante | charleston chiuso | tom basso | metà tom | tom alto | incidente | cavalcare | charleston aperto |

La maiuscola aggiunge un accento ( `S` ). `[kx]` colpisce insieme, `(k_s_x_)` è una tripletta, `{s}s` un colpo di grazia, `{tm}s` un rotolamento e `0` una pausa. `·` mantiene un battito silenzioso senza fermarsi. Su `<r>`, `t` è un tamburello. `<ly:d>` scrive incollando come `R L R L`. Altri colpi: rullante fantasma `sb`, cross-stick `s#`, grancassa acustica `k̶`, charleston a pedale `x̶` e campanello da corsa `r̸`.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
```

<a id="11-guitar-tab"></a>

## 11. Intavolatura per chitarra

Una fila TAB contiene corde e tasti esatti. Una forma tra parentesi graffe elenca le stringhe dalla più bassa (string 6 ) alla più alta (string 1 ); `-` lascia una corda muta, `x` è un attacco silenziato. I tasti 0–11 sono `0123456789AB`; un punto sopra aggiunge 12. La durata segue le parentesi graffe.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` e `<capo=2>` impostano lo strumento prima dello TAB. Nella vista cde gli stessi tasti sono scritti con lettere ( `{-dcaba}` ). La grammatica completa di TAB, compresi i liuti e i corsi per coppie, si trova nel riferimento TAB dell'editore.

Una riga TAB può andare a capo: una riga direttamente sotto di essa che inizia con una forma continua la riga senza un nuovo tag. Una parentesi breve come `{ff}` o `{2}` all'inizio di una riga è un'espressione o un prefisso abbellito, non una forma.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Due punti sopra aggiungono 24. Un numero prima di una forma fissa la nota su quelle stringhe: `<tb:g1> 1{----1-} 3{----5-} |`.

Su un rigo musicale di chitarra, i numeri delle dita e delle corde (sezione 9) guidano lo TAB automatico: `{f0}` richiede una corda vuota, `{f1}` – `{f4}` per una nota frettata e `{sN}` per la corda N. Le posizioni scritte TAB non vengono spostate.

<a id="12-document-options"></a>

## 12. Opzioni del documento

| Etichetta | Effetto |
| --- | --- |
| `<voicing=full>` | Voce intelligente: le funzioni scelgono una voce fluida che conduce attraverso una frase. Le note alte e basse scritte rimangono fisse. |
| `<voicing=off>` | Default: ogni funzione usa la sua intonazione chiusa sotto la sua nota più alta. |
| `<fifth=omit>` / `<fifth=keep>` | L'intonazione intelligente può eliminare la quinta perfetta/mantenerla |
| `<doubling=omit>` / `<doubling=allow>` | Non sono consentite lezioni ripetute di tonalità musicale nelle voci interne/doppi |
| `<third=omit>` | Voce di power-chord |
| `<temperament=just>` | Sintonizzazione della riproduzione: `equal` (predefinito), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 in Hz, 380–480 (predefinito 440 ) |

Senza questi tag di tono, la voce completa mantiene gli accordi completi. Dopo averne scritto uno, scrivi sia `fifth` che `doubling` in modo che il risultato sia esplicito.

<a id="13-typed-and-displayed-forms"></a>

## 13. Notazione digitata e visualizzata

L'editor mostra alcuni segni come simboli combinati. Entrambe le ortografie significano la stessa cosa e i file possono utilizzarle entrambe.

| Digitato | Visualizzato |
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

Un'alterazione viene memorizzata come una combinazione di tratti nella posizione dell'accidentale, qualunque sia l'ordine in cui è stata digitata: `4#9`, `49#` e `4̇#` diventano tutti `4̸̇` ; `3b9` diventa `3̶̇`. Per cercare diesis o bemolle in un file salvato, cercare il tratto (U+ 0338 diesis, U+ 0336 bemolle). Il testo incollato in formato Unicode composto, come `ḃ` o `ḅ`, viene letto come `b` con il punto di ottava combinato.

<a id="14-retired-spellings"></a>

## 14. Grafie obsolete

Queste forme più antiche non sono grammaticali; non scriverli. L'editor li converte una volta quando si apre un vecchio file.

| Vecchio | Corrente |
| --- | --- |
| `<title="…">`, `<composer="…">` | `# Title`, `### Composer` |
| `<tab> … </tab>` | `<tb:g1> …` |
| `<C:s1>`, `<L>`, `<s1-ly>` | `<ch:s1>`, `<ly>`, `<ly:s1>` |
| `</+8>`, `</-8>` | `<+0>` |
| `**…**`, `***…***` | `{ac}`, `{st}` prima di ogni nota (le vecchie sequenze di stelle vengono rimosse con un avviso) |
| `:\|x3`, `:\|×3` | `:\|*3` (il vecchio modulo viene ancora riprodotto ma non è stato riscritto) |
| Righe di commento `#` | righe di testo semplice |

<a id="15-writing-a-correct-script"></a>

## 15. Scrivere uno script corretto

Questa sezione raccoglie gli errori che le persone e gli assistenti AI commettono più spesso, con la regola che li evita.

### In quale ottava si trova un numero

I numeri semplici `1` – `7` si trovano in un'ottava: inizia sulla nota tonica della tonalità musicale pari o superiore al centro C ( C4 ) e rimane sotto C5. `8` e `9` dopo un numero lo spostano verso il basso o verso l'alto di un'ottava; non sono mai gradi di scala.

| tonalità | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| A minore (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Nessun rigo musicale cambia il registro per te: `1` su `<b>` o `<lh>` ha la stessa altezza musicale di `1` su `<s>`. Scrivi il basso e la mano sinistra con `8` o `88`. Gamme tipiche, in tonalità: numeri C: soprano `1` – `59` ( C4 – G5 ), contralto `58` – `29` ( G3 – D5 ), tenore `18` – `5` ( C3 – G4 ), basso `388` – `1` ( E2 – C4 ); pianoforte mano sinistra su `188` – `1` ( C2 – C4 ). I simboli degli accordi scritti in un rigo musicale (`[C]`, `[Am]`) suonano intorno allo C centrale su ogni rigo musicale, quindi una mano sinistra o un basso vengono invece scritti con numeri.

### Contare una misura

Conta ogni misura in note da un quarto. Deve corrispondere all'indicazione del tempo: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Solo l'anacrusis `<m0>` è più corto.

| misura in 4/4 | Conte |  |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | corretto |
| `3- 2 1-` | 2 + 1 + 2 = 5 | una battuta di troppo |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | corretto |

In 6/8 una battuta è un quarto puntato: `1' 2'`, `1_2_3_ 4_5_6_` e `1--` sono misure complete.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Testi che si adattano

In ogni misura, le sillabe più `_` e `*` devono essere uguali alle note di quella misura; pause e la seconda nota di una legatura di note non richiede sillaba. Mantieni le linee di misura della musica nella riga del testo. Coreano, giapponese e cinese accettano un carattere per nota, separato da spazi.

### Finali

`|>` segna solo l'inizio del primo finale, che si chiude con `:|`. Il secondo finale inizia subito dopo quel segno di ripetizione e non ha segno di apertura: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Solo un secondo finale più lungo di una misura necessita di `>|` (o `>||` ) alla fine. Una legatura di nota nel secondo finale (`~` sulla sua prima nota) continua la nota prima di `|>`.

### Chitarra

Una riga TAB è l'intera parte di chitarra: stampa la notazione e TAB e suona. Non riscrivere gli stessi accordi in una linea del rigo musicale `<g>`, altrimenti la chitarra li suonerà due volte. In una forma, `-` è una corda che non viene suonata e `x` è un colpo percussivo in sordina: un accordo D aperto è `{--0232}`, non `{xx0232}`.

### Una breve lista di controllo

1. Una linea di impostazioni con tempo, indicazione del tempo e tonalità; la tonalità minore termina in `m`.
2. Ogni linea musicale inizia con il tag del rigo musicale; `<p>`, `<guitar>` e `<drum>` sono indipendenti nella loro linea.
3. Ogni misura di ogni rigo musicale si somma all'indicazione del tempo e tutti i righi musicali di un sistema hanno lo stesso numero di misure.
4. Il basso e la mano sinistra utilizzano `8` o `88`; le voci mantengono il loro ordine e la loro portata.
5. In tonalità minore, `3b`, `6b` e `7b` per il minore naturale; `7` solo per il tono principale.
6. I testi si adattano alle note misura per misura.
7. Niente dalla sezione 14.

---

Grammatica TonalScript © 2026 il progetto TonalScript. Questo documento è concesso in licenza con [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Puoi condividerlo e adattarlo, anche commercialmente, con attribuzione. I nomi "TonalScript" e "TonalPad" non sono concessi in licenza da essa.
