# Grammatica di TonalScript

[Originale in inglese](GRAMMAR.md)

Con TonalScript si scrive la musica come testo semplice: melodia, ritmo, armonia, testo cantato, griglie di accordi, tablatura per chitarra e batteria. Un file TonalScript si legge in qualsiasi editor di testo, si può scrivere a mano o con un assistente IA e si apre nell'[editor di TonalScript](https://app.tonalscript.com/?lang=it) come partitura e come suono.

Questa è la grammatica attuale, quella di TonalScript 0.25.19 (dicembre 2026), ed è l’unica: una scrittura che non è descritta qui non è TonalScript. Ogni esempio completo in un blocco `tonalscript` è stato verificato con il motore di TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Indice: [Documento](#1-document) · [Altezza](#2-pitch) · [Ritmo](#3-rhythm) · [Accordi e armonia](#4-chords-and-harmony) · [Pentagrammi](#5-staves-and-layers) · [Testo cantato, accordi e scritte](#6-lyrics-chord-charts-and-score-text) · [Forma](#7-form-and-repeats) · [Segni d’ottava](#8-octave-signs) · [Espressione](#9-articulation-and-expression) · [Batteria](#10-drums-and-percussion) · [Tablatura per chitarra](#11-guitar-tab) · [Opzioni](#12-document-options) · [Forme visualizzate](#13-typed-and-displayed-forms) · [Scrivere uno script corretto](#14-writing-a-correct-script)

<a id="1-document"></a>

## 1. Documento

Un documento è una sequenza di righe. I tag si scrivono tra parentesi angolari: `<tempo=84>`, `<s>`, `<ly>`.

| Riga | Significato |
| --- | --- |
| `# Title` | Titolo. `## Subtitle` (sottotitolo), `### Composer` (compositore), `#### Lyricist` (autore del testo), `##### Arranger` (arrangiatore) e `###### Copyright` funzionano allo stesso modo: scrivi solo il nome, un livello per riga. Vale la prima riga di ogni livello. |
| `<tempo=84> <4/4> <1=C>` | Impostazioni: tempo in semiminime, metro e tonalità. |
| `<m1>` | Inizia la battuta 1 e un nuovo sistema. `<m2>`, `<m3>` … iniziano le battute successive. |
| `<s> 1 2 3 5 \|` | Una riga di musica: un tag di pentagramma, poi le note. |
| qualsiasi altra riga di parole | Testo semplice. Non viene mai suonato e non compare in partitura. |

Una riga di note senza tag continua il pentagramma della riga subito sopra. Dopo una riga vuota o una riga di parole è testo semplice, come le note scritte dopo un tag che sta da solo, per esempio `<drum>`. Una riga così non viene suonata e l’editor la segnala in un avviso. Inizia ogni riga di musica con il suo tag di pentagramma e non mettere note nei paragrafi di testo.

### Impostazioni

- **Tempo** `<tempo=84>`: semiminime al minuto, 30–240. Un’indicazione di tempo a parole può stare prima del numero o da sola: `<tempo=Allegro 120>` stampa *Allegro* in grassetto con ♩ = 120, mentre `<tempo=Andante mosso>` stampa le parole e mantiene il tempo già in corso (60 se apre il brano). Le parole iniziano con una lettera; un numero finale è sempre il tempo, quindi scrivi "Tempo I", non "Tempo 1".
- **Metro** `<3/4>`, `<6/8>`: numeratore 1–16, denominatore 2, 4, 8 o 16. `<4/4=C>` stampa il tempo ordinario con il segno C e `<2/2=C/>` stampa il tempo tagliato con ¢; il segno cambia solo ciò che si stampa.
- **Tonalità** `<1=C>`, `<1=F#>`, `<1=Bb>`; le tonalità minori finiscono in `m`: `<1=Am>`, `<1=C#m>`.

Un’impostazione scritta dopo un tag di battuta vale da quella battuta in poi, per tutti i pentagrammi: `<m5><tempo=90><3/4><1=G>`. Dopo una riga vuota e con una riga di pentagramma subito sotto, una riga come questa fa anche iniziare il passo da quella battuta, come una riga con il solo `<m5>`: una voce o una riga di testo cantato scritta lì per la prima volta, per esempio `<s.2>`, comincia dalla battuta 5. Tra le righe di uno stesso passo cambia soltanto l’impostazione.

### Anacrusi

`<m0>` è la battuta in levare (anacrusi), con la sua durata reale. `<m1>` la segue. Una riga di batteria inizia da `<m1>`, oppure scrive l’anacrusi come una pausa della stessa durata, per esempio `<d> 0_ | x x x x |`. I colpi di batteria nell’anacrusi non sono supportati.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Interruzioni di pagina

`<page>` inizia una nuova pagina dalla prima battuta scritta dopo il tag. Scrivilo da solo su una riga, sopra il `<mN>` della battuta, oppure dentro una riga di musica, prima della battuta. Agisce solo sull’impaginazione in Paper View, nella stampa e nel PDF: note, ritmo, numeri di battuta e riproduzione restano uguali. Una nuova pagina inizia sempre anche un nuovo sistema. Un `<page>` prima della prima battuta o dopo l’ultima non ha effetto.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Più brani in uno script

Un `# Title` scritto sotto della musica inizia un altro brano quando la musica ricomincia da capo: le righe sotto il titolo fissano un metro, un tempo o una tonalità, oppure un pentagramma che contiene già musica viene scritto di nuovo senza numero di battuta o a partire da un numero precedente.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

Il brano sopra si chiude con una stanghetta finale. Il nuovo brano inizia su un nuovo sistema, con le proprie righe di titolo e nomi `#`–`#####`, e mostra di nuovo tonalità, metro e tempo; la riga di copyright `######` vale per l’intero script. Scrivi `<page>` sopra il titolo per passare a una nuova pagina. Un `<mN>` indica una sola battuta in tutto lo script, quindi la numerazione prosegue: l’editor scrive `<mN>` sotto il titolo successivo e rinumera quel brano quando la musica che lo precede si allunga o si accorcia, mentre la partitura stampata conta ogni brano di nuovo da 1. Tonalità, metro e tempo restano validi finché il nuovo brano non scrive i propri. Ritornelli, D.C., D.S. e indicazioni dinamiche non passano mai da un brano all’altro. Tutti i brani usano gli stessi pentagrammi dello script.

Una riga `# ` è sempre un titolo o un nome, mai un’annotazione. Scrivi le annotazioni come semplici righe di testo, senza `#`.

<a id="2-pitch"></a>

## 2. Altezza

### Numeri: gradi della tonalità

`1`–`7` sono i gradi della scala maggiore costruita sulla tonica, `0` è una pausa. In do maggiore `1` è C4 (il do centrale).

| Scrivi | Significato |
| --- | --- |
| `1 2 3 4 5 6 7` | In do maggiore: C D E F G A B (do re mi fa sol la si) |
| `19` / `18` | Un’ottava sopra / sotto. `199` è due ottave sopra. Ogni segno in più sposta di un’altra ottava: `1888` è tre ottave sotto. I segni opposti si annullano: `198` = `1`. |
| `4#` / `7b` | Un semitono sopra / sotto. `##` e `bb` sono ammessi. |
| `0` | Pausa |

Lo stesso numero indica la stessa altezza ovunque compaia: in una melodia, come nota più acuta di un accordo o come basso.

**Le tonalità minori si scrivono alla lettera.** I numeri restano i gradi della scala maggiore con la stessa tonica, quindi la scala minore naturale si scrive `1 2 3b 4 5 6b 7b`. In la minore un semplice `3` è C♯ e `3b` è C. Nulla viene abbassato automaticamente.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Lettere: nomi delle note

L’editor può mostrare e modificare la stessa musica con i nomi delle note al posto dei numeri (vista **cde**). Le lettere minuscole si scrivono alla tedesca, `c d e f g a h`: `h` è B (si) e `hb` è B♭ (si bemolle). Le sigle degli accordi in maiuscolo restano internazionali: `[B]` è si maggiore e `[Bb]` si bemolle maggiore. Le lettere senza segni seguono l’armatura di chiave: in la maggiore `a h c d e f g` corrisponde a A B C♯ D E F♯ G♯. Scrivi `♮` per un bequadro, `#` e `b` per un diesis o un bemolle assoluto. I segni d’ottava `9`/`8` e tutti i segni di ritmo funzionano come con i numeri.

Un file TonalScript viene salvato in numeri; l’editor converte da una vista all’altra e il passaggio non cambia mai la musica. Sullo schermo scegli la vista che leggi più facilmente, ma scrivi in numeri i file e le risposte dell’IA: un file di testo scritto in lettere non suona (una semplice `d` verrebbe perfino letta come l’accordo d). Fanno eccezione le lettere dei tasti nella tablatura, come `{-dcaba}`, che in un file si leggono allo stesso modo.

<a id="3-rhythm"></a>

## 3. Ritmo

Una nota senza segni è una semiminima. I segni seguono l’altezza.

| Scrivi | Significato |
| --- | --- |
| `1` | Semiminima |
| `1_` `1__` `1___` | Croma, semicroma, biscroma. Ogni `_` dimezza la durata. |
| `1'` | Punto di valore: `1'` è una semiminima puntata, `1_'` una croma puntata. |
| `1-` `1--` `1---` | Ogni `-` aggiunge una semiminima: minima, minima puntata, semibreve. |
| `1_ 1_~` | Legatura di valore: `~` segna la nota d’arrivo, che ripete la stessa altezza. |
| `(1_2_3_)` | Terzina: tre note uguali nel tempo di due. |
| `(!1_2_3_)` | La stessa terzina, stampata senza parentesi né numero. `!` vale per tutti i gruppi irregolari. |
| `0` `0_` `0-` | Le pause usano gli stessi segni. |
| `\|` | Stanghetta. `\|\|` è una doppia stanghetta. |

Le note brevi scritte senza spazi sono unite da una stessa travatura: `1_2_3_4_`. Uno spazio inizia un nuovo gruppo: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Accordi e armonia

### Note simultanee

Le note tra parentesi quadre suonano insieme; puoi scriverle dall’alto in basso o in qualsiasi ordine: `[531]` è G E C in do maggiore. I segni di ritmo vanno dopo la parentesi: `[531]-` è una minima.

### Sigle degli accordi in un pentagramma

Una maiuscola dopo `[` è la sigla di un accordo che suona: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Usa i nomi internazionali delle fondamentali (B è si naturale, Bb è si bemolle). Le minuscole tra parentesi quadre sono note letterali solo nella vista cde dell’editor; in un file scrivile in numeri (`[531]`). Un accordo maggiore con sesta aggiunta si scrive come accordo minore settima sullo stesso basso, `[Am7/C]`, non `[C6]`. Sono accettate le grafie comuni come `CM7`, `C^7`, `Cmin7`, `Cø7` e `C°7`.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funzioni armoniche

Una funzione indica un accordo in base al suo ruolo nella tonalità. Le maiuscole sono accordi maggiori, le minuscole minori. Le lettere seguono la teoria funzionale tedesca.

| Scrivi | In do maggiore |
| --- | --- |
| `T` `S` `D` | Tonica C, sottodominante F, dominante G (accordi maggiori) |
| `t` `s` `d` | Do minore, fa minore, sol minore |
| `DD` / `SS` | Dominante della dominante (re maggiore) / sottodominante della sottodominante (si bemolle maggiore) |
| `Tp` `Sp` `Dp` | Accordi relativi (*Parallelklang*) minori: la minore, re minore, mi minore |
| `TP` | La maggiore |
| `Tg` `Dg` | Accordi controrelativi (*Gegenklang*): mi minore, si minore |
| `N` / `n` | Un semitono sopra: re bemolle maggiore / re bemolle minore |
| `Dv` | Accordo diminuito: B D F |
| `Dvv` | Settima diminuita: B D F A♭. `DV` è lo stesso accordo. |

Ecco come ogni lettera dopo la prima trasforma l’accordo:

| Lettera | Da un accordo maggiore | Da un accordo minore |
| --- | --- | --- |
| `p` / `P` | fondamentale una terza minore sotto | fondamentale una terza minore sopra |
| `g` / `G` | fondamentale una terza maggiore sopra | fondamentale una terza maggiore sotto |
| `N` / `n` | fondamentale un semitono sopra | fondamentale un semitono sopra |
| `v` | fondamentale una terza maggiore sopra, accordo diminuito | stessa fondamentale, accordo diminuito |
| `v` dopo `v` | aggiunge la settima diminuita | |

Una lettera di relazione maiuscola dà un accordo maggiore, una minuscola un accordo minore. Regole:

- Una funzione ha al massimo tre lettere, senza contare `v`.
- Solo `DD` e `SS` ripetono una lettera. Un’altra `T`, `S` o `D` inizia un nuovo accordo: `TSD` sono tre accordi, `T S D`.
- Le lettere di relazione non si ripetono: `Tpp` non è un accordo.
- Il ritmo si scrive dopo tutte le lettere: `T_` è un accordo di una croma, `T_S_D_` tre accordi di una croma.

**Colori e settime**, da scrivere dopo le lettere della funzione:

| Scrivi | Accordo su C |
| --- | --- |
| `T'` / `T"` | Accordo di settima C E G B♭ (C7) / di settima maggiore C E G B (Cmaj7) |
| `T~` | Quarta sospesa C F G |
| `T9` | Seconda sospesa C D G |
| `T99` | Accordo aumentato C E G♯ |
| `T8` / `T88` | Disposizione drop 2 / drop 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–funzione–basso (SFB)

Un numero prima della funzione è la **nota più acuta**; l’accordo si costruisce sotto. Un numero dopo la funzione è il **basso**. Un segno di rivolto alla fine sceglie il rivolto senza che tu debba scrivere il basso.

| Scrivi | Risultato in do maggiore |
| --- | --- |
| `5T` | Accordo di do maggiore con G in alto: G E C |
| `19T` | C5 in alto: C5 G4 E4 |
| `5T1.` | G in alto, C4 scritto al basso |
| `19T18.` | C5 G4 E4 sopra C3 |
| `T.` `T,` `T:` `T;` | Basso sulla fondamentale, terza, quinta, settima |
| `T/` `T\` | Basso sulla seconda, quarta |

Un segno di rivolto mette il basso nel registro più vicino sotto l’accordo. Un accordo ha al massimo quattro note reali.

Una nota acuta estranea alla semplice triade la completa: `4T` è una quarta sospesa (C F G), `7T` aggiunge la settima maggiore, `6T` suona l’accordo sul 6 (la minore, scritto `6Tp`) e `2T` mantiene la terza e diventa una nona aggiunta (C E G D). I segni espliciti prevalgono: `2T9` è una seconda sospesa.

L’armonia dura quanto la prima nota acuta scritta; se manca, quanto la prima nota di basso; altrimenti segue il ritmo della funzione stessa (una semiminima se non indicato).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Pentagrammi e voci

| Tag | Pentagramma |
| --- | --- |
| `<1>` `<2>` `<3>` | Pentagrammi generici in chiave di violino, in ordine di numero |
| `<s>` `<a>` `<t>` `<b>` | Soprano, contralto, tenore (chiave di violino 8vb), basso |
| `<p>` poi `<rh>` e `<lh>` | Doppio pentagramma del pianoforte, mano destra e mano sinistra |
| `<g>` | Pentagramma della chitarra con tablatura |
| `<d>` / `<r>` | Batteria / percussioni su una linea |

Un numero dopo la lettera indica un altro pentagramma dello stesso tipo (`<s2>`, `<rh2>`). Un punto aggiunge una voce indipendente sullo stesso pentagramma: `<s.2>`, `<rh.2>`. I tag di strumento, da soli su una riga, scelgono il suono: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` e altri. Su un pentagramma `<g>` lo strumento stabilisce anche il nome, la chiave, l’accordatura e lo stile della tablatura: `<g> <lute>` mostra lettere francesi, `<g> <theorbo>` cifre italiane, e uno strumento melodico come `<g> <cello>` non ha tablatura.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Le due mani

Le due mani di uno strumento a tastiera (`<rh>` e `<lh>`) si abbinano da sole. Vale per ogni strumento a due mani: pianoforte, piano elettrico, organo, clavicembalo e gli altri. Scrivi le note in una mano e le funzioni da sole nell’altra. Una funzione da sola non ha né una nota acuta scritta né un basso scritto.

Una funzione nella mano sinistra si colloca sotto la nota della mano destra. La mano sinistra suona un accordo alla portata della mano: il basso nel registro grave (circa E2–D3) e, subito sopra, due note interne ravvicinate, tutte sotto la nota della mano destra.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Qui la mano sinistra suona G2 D3 G3 sotto B4, C3 E3 G3 sotto A4, D3 F♯3 A3 sotto G4, e G2 D3 B3 sotto F♯4, che è una nota di passaggio: l’accordo resta una semplice tonica.

Una funzione nella mano destra si colloca sopra la nota della mano sinistra. Quella nota di basso sceglie il rivolto (fondamentale, terza, quinta o settima; ogni altra nota lascia lo stato fondamentale), la mano destra suona tre voci superiori in posizione stretta da F3 in su, e la mano sinistra suona da sola il basso.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Qui la seconda `T` si trova sopra E3 e diventa `T,`. Una `D` sopra la propria settima (F sotto un accordo di G) si analizza come V⁴₂.

- Sotto una nota acuta, una funzione senza segno di rivolto è allo stato fondamentale; un segno di rivolto o un numero di basso scritto sceglie comunque il basso. Una nota acuta estranea all’accordo (una nota di passaggio) determina solo il registro.
- Quando l’altra mano ha una pausa, l’accordo resta nel grave e suona da sé tutte le sue note.
- Le voci si abbinano per numero (`<rh.2>` con `<lh.2>`); se l’altra mano non ha una voce con quel numero, si usa la sua prima voce. Quando entrambe le mani scrivono funzioni, non si abbina nulla.
- Le note acute scritte, i bassi scritti, i segni di rivolto e gli accordi tra parentesi quadre restano esattamente come sono scritti.

Smart voicing (`<voicing=full>`) continua a scegliere tra le disposizioni possibili sopra un basso. Con Smart voicing e `<doubling=omit>` le voci superiori non ripetono la nota del basso, in nessuna ottava, e quindi non procedono mai per ottave con il basso: una triade conserva le altre due note (sopra la fondamentale, terza e quinta). In questo caso `<fifth=omit>` toglie la quinta solo se restano due note superiori, come in un accordo di settima (terza e settima).

Le sigle degli accordi seguono ovunque la stessa regola: quando il basso di un altro pentagramma è la settima di un accordo scritto, l’analisi legge l’accordo di settima. Vale anche quando Smart voicing omette la quinta dell’accordo.

### Altri pentagrammi: `bass=` e `top=`

I pentagrammi che non sono le due mani di uno stesso strumento non si abbinano mai da soli: voci di un coro, pentagrammi numerati, voci della chitarra. In questi casi indica nel tag la voce da seguire. `bass=` mette ogni funzione da sola sopra la nota che suona nella voce indicata, come una mano destra sopra la sinistra; `top=` la mette sotto la nota che suona nella voce indicata, come una mano sinistra sotto la destra.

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

Scrivi l’attributo una volta sola; le righe successive di quella voce usano il tag semplice. Una voce accetta `bass=` oppure `top=`, non entrambi. Tra due mani l’attributo serve solo per un abbinamento diverso da quello automatico.

Ogni pentagramma ha il proprio scorrimento nel tempo. I tag di battuta allineano i pentagrammi: scrivi `<m2>` prima della seconda battuta di ogni pentagramma, oppure metti una riga con il solo `<m2>` prima dei pentagrammi di quel sistema.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Testo cantato, griglie di accordi e scritte in partitura

Le righe di dati seguono il pentagramma a cui si riferiscono. Un nome dopo `:` indica esplicitamente il pentagramma.

| Riga | Significato |
| --- | --- |
| `<ly> …` | Testo cantato, una sillaba per nota. `<ly:s>` si riferisce al soprano, `<ly2:s>` è la strofa 2. `<ly^:s>` stampa la riga sopra il pentagramma. |
| `<ch> …` | Sigle degli accordi mostrate sopra il pentagramma. Riga muta. |
| `<fn> …` | Funzioni mostrate come numeri romani sotto il pentagramma più basso. Riga muta. |
| `<tx> … </tx>` | Scritta in partitura, su una sola riga. |
| `<pd> …` | Pedale di risonanza (pianoforte) o lascia vibrare (chitarra), un segno per nota. Dati muti. |
| `<tb:g1> …` | Tablatura per chitarra del pentagramma `g1` (sezione 11). |

**Testo cantato.** Separa le sillabe con spazi e mantieni le stanghette della musica. Un trattino finale unisce le sillabe di una parola (`Morn- ing`), `_` prolunga la sillaba precedente sulla nota successiva e `*` salta una nota. Un `^` dopo il numero della strofa (`<ly^:s>`, `<ly2^:s.2>`) stampa quella riga sopra il pentagramma, per esempio per un solo che condivide il pentagramma con il coro.

**Più strofe.** `<ly2:s>` sotto `<ly:s>` è la seconda strofa, `<ly3:s>` la terza. Le note con più di una strofa si ripetono da sole (sezione 7). `<lyric-repeat=off>` nella riga delle impostazioni disattiva la ripetizione: tutte le strofe restano stampate e i ritornelli scritti mantengono il loro numero.

**Griglie di accordi.** In una battuta che contiene solo accordi, questi si dividono la battuta in parti uguali: in 4/4 `[C] [G]` mette G sul movimento 3. Se la battuta contiene un prolungamento, una pausa o un segno di ritmo, gli accordi seguono il ritmo delle note: un accordo senza segni vale una semiminima, ogni `-` lo tiene per una semiminima in più e `0` è una pausa di semiminima, quindi `[C] - - [G]` mette G sul movimento 4. `·` nasconde un accordo sul suo movimento. Una riga `<ch>` è solo un’indicazione; per sentire gli accordi, scrivili in un pentagramma.

**Stanghette nelle righe.** Le righe di testo cantato, accordi, funzioni e pedale riprendono le stanghette della loro musica. `|`, `||`, `|]`, `|:`, `:|`, `:|*3`, `|>` e `>|` valgono lì una stanghetta ciascuna, nel testo cantato anche attaccate a una parola. Solo la riga di musica stabilisce ritornelli e caselle. Per stampare una stanghetta dentro una parola, metti la parola tra virgolette: `"a|b"`. Una battuta vuota in una riga di testo cantato non salta note: scrivi `*` per ogni nota senza sillaba.

**Funzioni in una griglia.** `<fn> T | D' T |` mostra I, V⁷, I in do maggiore. In una riga `<fn>` `D` indica la dominante; in una riga `<ch>` `D` è l’accordo di re maggiore. Una riga `<fn>` segue lo stesso ritmo di una riga di accordi: `<fn> T - - D |` mette I sul movimento 1 e V sul movimento 4, e `T_` o `D__` accorcia una funzione come in un pentagramma. Le parentesi quadre in una riga `<fn>` sono sigle di accordi letterali; scrivi le funzioni senza parentesi.

**Scritte in partitura.** `<tx> rit. </tx>`, da solo su una riga, va sulla prima battuta della riga di musica sopra; `<tx> <m5> a tempo </tx>` indica la battuta. Dentro una riga di musica segna il movimento in cui si trova. Le indicazioni di organico come "Tutti", "Solo", "S solo" o "Chor" si stampano in grassetto, e le indicazioni esecutive come "cresc.", "dim.", "rit.", "poco a poco cresc." o "(cresc.)" in corsivo.

**Pedale.** Una riga `<pd>` contiene un segno per ogni nota attaccata: `P` abbassa il pedale di risonanza su quella nota (se è già abbassato, lo cambia), `*` lo rialza dopo quella nota e `-` lo lascia com’è. `|` può separare le battute. Al pianoforte le due mani condividono il pedale, stampato con le parentesi Ped.; su un pentagramma di chitarra la stessa riga lascia vibrare le note. La riproduzione, l’esportazione MIDI e l’uscita MIDI la seguono (CC64). Non cambia mai le note. All’organo, al clavicembalo e sulle altre tastiere senza pedale di risonanza la riga viene conservata, ma resta nascosta e muta.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Dati su più righe.** Una riga di testo cantato, di accordi o di pedale chiusa dal proprio tag con una barra obliqua può continuare su più righe e si legge come una sola: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. I tag di pentagramma non si chiudono mai. Una riga di tablatura continua senza tag di chiusura: una riga senza tag subito sotto, che inizia con un diagramma di tablatura, prosegue la stessa riga (sezione 11).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Forma e ritornelli

| Scrivi | Significato |
| --- | --- |
| `\|: … :\|` | Ritornello semplice (il passo si suona due volte) |
| `:\|*3` | Tre esecuzioni in tutto (2–16) |
| `\|>` … `:\|` | Casella di prima volta. La casella di seconda volta segue il segno di ritornello; `>\|` chiude una seconda casella più lunga, `>\|\|` con la parentesi chiusa. |
| `%` | Ripete la battuta precedente; da solo nella sua battuta, anche nelle righe di batteria |
| `\|\|` | Doppia stanghetta |
| `\|]` | Stanghetta finale |
| `<m8><d.c. al fine>` | Rimandi a una battuta: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Sezione A dalla battuta 1. `@[>ABBA]` stabilisce l’ordine di esecuzione. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Ripetizione delle strofe.** In ogni voce di un canto la ripetizione automatica va dalla prima all’ultima battuta in cui una nota porta due o più strofe, con tutte le battute intermedie. Se questi passi si sovrappongono in voci diverse, condividono un solo ritornello. Il numero più alto di strofe su una singola nota stabilisce quante volte si suona, fino a 16. Un ritornello scritto ha la precedenza dove si sovrappone ad altre battute. Sulle stesse battute vale il numero più alto, ma con le caselle di prima e seconda volta resta il numero scritto. Qui la musica si suona due volte, una per strofa:

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

Una legatura di valore (`~`) sulla prima nota della seconda casella prolunga la nota scritta prima della prima casella, non l’ultima nota della prima casella. Qui entrambe le caselle tengono il C della seconda battuta:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Segni d’ottava

`<+8>` suona la musica che segue in quel pentagramma un’ottava sopra e stampa 8va; `<-8>` un’ottava sotto, con 8vb. `<+0>` torna al registro normale. Ogni segno sostituisce il precedente e non si somma mai; non esiste un tag di chiusura.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articolazione ed espressione

Una legatura di portamento racchiude due o più note tra asterischi singoli. Ogni altro segno è un prefisso tra parentesi graffe, scritto subito prima della nota, dell’accordo o della funzione a cui si riferisce. I prefissi si sommano: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Scrivi | Significato |
| --- | --- |
| `*1_2_ 3*` | Legatura di portamento |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, accento, marcato, corona |
| `{ppp}` … `{fff}` | Dinamica: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dinamica editoriale: si suona come quella normale e si stampa tra parentesi |
| `3 {br}4` | Segno di respiro dopo 3: scrivilo prima della nota che segue il respiro |
| `3 {cs}4` | Cesura dopo 3, scritta allo stesso modo |
| `{ap}[531]` | Accordo arpeggiato |
| `{2}1` `{32}1` | Note di abbellimento (acciaccature) prima della nota |
| `*{2}3*` | Legatura dalla nota di abbellimento alla nota principale; gli asterischi racchiudono solo questa coppia |
| `{tr}3` | Trillo con la nota superiore della scala; `{tr#}` / `{trb}` la alterano |
| `{mo}` / `{mo/}` | Mordente superiore / inferiore |
| `{tm}` `{tm/}` `{tm//}` | Tremolo in biscrome, crome, semicrome |
| `{tn}5` / `{tn/}5` | Gruppetto / gruppetto rovesciato; `{tn#}` / `{tnb}` alterano la nota superiore |
| `{cr}1` … `{/cr}4` | Forcella di crescendo; `{/cr}` la chiude prima della nota in cui finisce |
| `{dim}1` … `{/dim}4` | Forcella di diminuendo, chiusa allo stesso modo |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Dinamiche accentate su una sola nota; dopo `{fp}` si prosegue piano |
| `{fe}0` `{f}0` | Una corona o un’indicazione dinamica su una pausa |
| `{ca}4` / `{(ca)}4` | Alterazione di cortesia, semplice o tra parentesi; il suono non cambia |
| `{f0}` … `{f5}` | Numero del dito (0 = corda a vuoto); su un accordo una cifra per nota a partire dal basso: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Numero di corda cerchiato; `{f2}{s3}5` combina i due segni |
| `·` `·_` `·'` | Pausa invisibile: mantiene il tempo di una voce e non stampa nulla, anche dentro un gruppo irregolare: `(1_·_3_)` |

Gli accenti suonano più forte e le note staccate durano la metà. Archi, legni e ottoni solisti li modellano come un vero esecutore: lo staccato scatta e si spegne subito, l’accento attacca con forza e poi si placa. Una forcella finisce anche prima dell’indicazione dinamica o della forcella successiva della sua parte. Un’indicazione dinamica agisce nella propria voce; una voce senza dinamiche proprie segue quelle delle altre voci del suo pentagramma. `<groove=swing>` o `<groove=inegal>` cambia l’esecuzione, non la notazione. Lo swing ritarda ogni nota che inizia sulla seconda croma di un movimento, anche dopo una nota puntata, una legatura di valore o una pausa.

Nella vista cde un’indicazione completa ha la precedenza su un abbellimento: `{f}g` è un sol forte. L’acciaccatura fa si scrive `{f_}g`.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Altri segni per tastiera.** Questi segni provengono dalle edizioni a stampa per tastiera. Gli abbellimenti usano le note della tonalità e stanno dentro la durata della nota scritta.

| Scrivi | Significato (note di esempio in do maggiore) |
| --- | --- |
| `{mo~}5` | Mordente superiore lungo: G A G A G |
| `{mo+}5` | Mordente superiore che termina dal basso: G A G F G |
| `{upprall}5` | Dalla nota inferiore, poi due volte dall’alto: F G A G A G |
| `{upmordent}5` | Lo stesso, con un’ultima salita dal basso: F G A G A G F G |
| `{downprall}5` | Dall’alto, passando per la nota inferiore: A G F G A G |
| `{downmordent}5` | Lo stesso, con un’ultima salita dal basso: A G F G A G F G |
| `{prallmordent}5` | Due volte dall’alto, poi una volta dal basso: A G A G F G |
| `{downprall+}5` | `{downprall}` con la nota inferiore alzata di un semitono: A G F♯ G A G |
| `{prallmordent+}5` | `{prallmordent}` con entrambe le note vicine alzate di un semitono: A♯ G A♯ G F♯ G |
| `{mordentturn}5` | Un mordente inferiore, poi un gruppetto ritardato |
| `5 {lateturn+}5~` | Gruppetto su una nota con legatura di valore: la nota è tenuta per il primo terzo, poi segue il gruppetto con entrambe le note vicine alzate di un semitono |
| `{ap+}[531]` | Un unico arpeggio dalla nota più grave alla più acuta attraverso le due mani; si scrive sull’accordo di ciascuna mano |
| `{lowerstaff}58` | In `<rh>`: stampa la nota sul pentagramma della mano sinistra. La suona sempre la mano destra. |
| `:\|{fe}` | Corona sopra e sotto la stanghetta di ritornello di una parte per tastiera. È solo stampata; nessuna nota si allunga. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Segni estesi a più note.** Un segno di chiusura dopo l’ultima nota estende `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` o `{fe}` a tutte le note fino alla chiusura: `{st}1 2 3 4{/st}`. Un prefisso senza la propria chiusura vale sempre per una sola nota. I segni estesi possono attraversare le stanghette e sommarsi: `{st}{ac}1 2{/ac} 3{/st}`. Le dinamiche non hanno chiusura, perché un’indicazione dinamica dura fino alla successiva.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

Le **note guida** si suonano ma non si cantano, per esempio un’introduzione scritta in un pentagramma vocale. `{cu}` … `{/cu}` le stampa in grandezza normale e `{cu-}` … `{/cu-}` in piccolo. Suonano con il pianoforte, Chimera non le canta mai e le righe di testo cantato le saltano: nel testo non serve quindi nessun `*`. Dove le note guida si sovrappongono a note cantate, scrivile in un’altra voce (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` e `{cs}` appartengono alla nota precedente del pentagramma e devono essere seguiti da una nota; non cambiano il ritmo. Un passo corale con indicazioni di tempo a parole, una dinamica editoriale, un respiro, una cesura e un testo cantato sopra il pentagramma:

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

`<d>` è una batteria, `<r>` un pentagramma per percussioni a una linea. Su `<d>` ogni strumento è una lettera; i numeri 1–9 inseriscono le stesse lettere.

| Tasto | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lettera | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Suono | cassa | rullante | charleston chiuso | tom basso | tom medio | tom alto | crash | ride | charleston aperto |

La maiuscola aggiunge un accento (`S`). `[kx]` suona i due insieme, `(k_s_x_)` è una terzina, `{s}s` un colpo di abbellimento (flam), `{tm}s` un rullo e `0` una pausa. `·` lascia muto un movimento senza stampare una pausa. `<ly:d>` scrive l’alternanza delle mani, per esempio `R L R L`. Altri colpi: `sb` ghost note di rullante, `s#` cross-stick, `kb` grancassa acustica, `xb` charleston a pedale, `r#` campana del ride, `c#` splash e `rb` piatto china.

Su `<r>` i numeri sono strumenti a percussione. `b` o `#` dopo il numero dà un altro suono:

| Numero | da solo | con `b` | con `#` |
| --- | --- | --- | --- |
| `1` | maracas | cabasa | vibraslap |
| `2` | campanaccio | agogô grave | agogô acuto |
| `3` | triangolo aperto | triangolo smorzato | conga grave |
| `4` | bongo acuto | bongo grave | conga acuta aperta |
| `5` | güiro breve | conga acuta smorzata | güiro lungo |
| `6` | woodblock acuto | woodblock grave | timbale acuto |
| `7` | battito di mani | fischietto breve | fischietto lungo |
| `8` | claves | cuíca smorzata | timbale grave |
| `9` | tamburello | tamburello smorzato | cuíca aperta |

Le lettere della batteria valgono anche su `<r>`, dove `t` è un tamburello. Su `<d>` uno strumento a percussione si scrive con il suo nome tra parentesi graffe, per esempio `{claves}`, `{hi-bongo}` o `{hand-clap}`.

**Segni di espressione.** Entrambe le righe accettano `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` e le dinamiche, le forcelle e gli intervalli di note della sezione 9: `{mf}c--- | {f}c--- |` o `{st}1 2{/st} {ac}8 {fe}0 |`. Un accento rende più forte lo stesso suono. Le legature di frase e gli abbellimenti di altezza come `{tr}` qui non si usano.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tablatura per chitarra

Una riga di tablatura indica corde e tasti esatti. Un diagramma tra parentesi graffe elenca le corde dalla più grave (corda 6) alla più acuta (corda 1); `-` lascia muta una corda, `x` è un attacco stoppato. I tasti 0–11 si scrivono `0123456789AB`; un punto sopra aggiunge 12.

Digita `_` o `__` dopo il diagramma. Script mette una o due linee sotto ogni tasto suonato e sotto ogni `x` stoppata. Per esempio, `{-3----}_` diventa `{-3̲----}` e `{0--23-}__` diventa `{0̳--2̳3̳-}`. Per una croma puntata digita `_'`. L’apostrofo si scrive una sola volta, dopo la parentesi di chiusura, come in `{-3̲----}'` o `{-3̲2̲0̲1̲0̲}'`. Una semiminima puntata si scrive `{x32010}'`. Il `-` che prolunga la durata viene per ultimo, come in `{x32010}'-`.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` e `<capo=2>` impostano lo strumento prima della tablatura. Nella vista cde gli stessi tasti si scrivono con le lettere (`{-dcaba}`). La grammatica completa della tablatura, compresi i liuti e i cori (corde doppie), si trova nella guida alla tablatura dell’editor.

Una riga di tablatura può continuare: una riga subito sotto che inizia con un diagramma prosegue la stessa riga senza un nuovo tag. Una graffa breve come `{ff}` o `{2}` all’inizio di una riga è un prefisso di espressione o di abbellimento, non un diagramma.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Due punti sopra aggiungono 24. Un numero prima di un diagramma fissa quella nota su quelle corde: `<tb:g1> 1{----1-} 3{----5-} |`.

Su un pentagramma di chitarra i numeri di dito e di corda (sezione 9) guidano la tablatura automatica: `{f0}` chiede una corda a vuoto, `{f1}`–`{f4}` una nota tastata e `{sN}` la corda N. Le posizioni scritte in tablatura non vengono spostate.

<a id="12-document-options"></a>

## 12. Opzioni del documento

| Tag | Effetto |
| --- | --- |
| `<voicing=full>` | Smart voicing (disposizione intelligente degli accordi): le funzioni scelgono una condotta delle voci scorrevole lungo la frase. Le note acute e i bassi scritti restano fissi. |
| `<voicing=off>` | Predefinito: ogni funzione usa la sua posizione stretta sotto la nota acuta. Se quattro voci non possono contenere tutte le note, si omette prima la quinta giusta, poi la fondamentale di un accordo di settima. La terza e la settima restano, e un avviso segnala la nota mancante. |
| `<fifth=omit>` / `<fifth=keep>` | Smart voicing può omettere la quinta giusta / la mantiene |
| `<doubling=omit>` / `<doubling=allow>` | Nessuna nota raddoppiata nelle voci interne, in nessuna ottava / raddoppi ammessi |
| `<third=omit>` | Disposizione a power chord |
| `<temperament=just>` | Temperamento della riproduzione: `equal` (predefinito), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 in Hz, 380–480 (predefinito 440) |

Senza i tag di quinta, raddoppio e terza, il modo Full mantiene gli accordi completi. Se ne scrivi uno, scrivi sia `fifth` sia `doubling`, così il risultato è esplicito.

<a id="13-typed-and-displayed-forms"></a>

## 13. Forme digitate e forme visualizzate

L’editor mostra alcuni segni come simboli combinati. Le due grafie hanno lo stesso significato e nei file puoi usare l’una o l’altra.

| Digitato | Visualizzato |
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

Un’alterazione viene salvata come un solo tratto combinato, nella posizione dell’alterazione, in qualunque ordine sia stata digitata: `4#9`, `49#` e `4̇#` diventano tutti `4̸̇`; `3b9` diventa `3̶̇`. Per cercare diesis o bemolli in un file salvato, cerca il tratto (U+0338 diesis, U+0336 bemolle). Un testo incollato in forma Unicode composta, come `ḃ` o `ḅ`, si legge come `b` con il punto d’ottava combinato.

<a id="14-writing-a-correct-script"></a>

## 14. Scrivere uno script corretto

Questa sezione raccoglie gli errori più frequenti, di persone e assistenti IA, ciascuno con la regola che lo evita.

### In quale ottava si trova un numero

I semplici numeri `1`–`7` stanno in una sola ottava. Inizia sulla tonica, che si trova sul do centrale (C4) o più in alto, ma sotto C5. `8` e `9` dopo un numero lo abbassano o lo alzano di un’ottava; non sono mai gradi.

| Tonalità | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| do maggiore (C) | C4 | G4 | B4 | C3 | G3 | C2 |
| sol maggiore (G) | G4 | D5 | F♯5 | G3 | D4 | G2 |
| fa maggiore (F) | F4 | C5 | E5 | F3 | C4 | F2 |
| la minore (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Nessun pentagramma cambia il registro al posto tuo: `1` su `<b>` o `<lh>` è la stessa altezza di `1` su `<s>`. Scrivi il basso e la mano sinistra con `8` o `88`. Estensioni tipiche, con i numeri di do maggiore: soprano `1`–`59` (C4–G5), contralto `58`–`29` (G3–D5), tenore `18`–`5` (C3–G4), basso `388`–`1` (E2–C4); mano sinistra del pianoforte circa `188`–`1` (C2–C4). Le sigle di accordi scritte in un pentagramma (`[C]`, `[Am]`) suonano intorno al do centrale su ogni pentagramma, quindi una mano sinistra o un basso si scrive in numeri.

### Contare una battuta

Conta ogni battuta in semiminime. Il totale deve corrispondere al metro: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Solo l’anacrusi `<m0>` è più corta.

| Battuta in 4/4 | Conto | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | corretto |
| `3- 2 1-` | 2 + 1 + 2 = 5 | un movimento di troppo |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | corretto |

In 6/8 un movimento è una semiminima puntata: `1' 2'`, `1_2_3_ 4_5_6_` e `1--` sono battute complete.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Un testo cantato che coincide con le note

In ogni battuta le sillabe più `_` e `*` devono essere tante quante le note di quella battuta; le pause e la seconda nota di una legatura di valore non prendono sillaba. Mantieni nella riga di testo le stanghette della musica. In coreano, giapponese e cinese scrivi un carattere per nota, separando i caratteri con spazi.

### Prima e seconda volta

`|>` segna solo l’inizio della casella di prima volta, che si chiude con `:|`. La casella di seconda volta inizia subito dopo quel segno di ritornello e non ha un segno di apertura: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Solo una seconda casella più lunga di una battuta ha bisogno di `>|` (o `>||`) alla fine. Una legatura di valore all’inizio della seconda casella (`~` sulla prima nota) prolunga la nota che precede `|>`.

### Chitarra

Una riga di tablatura è l’intera parte di chitarra: stampa notazione e tablatura, e suona. Non scrivere di nuovo gli stessi accordi in una riga di pentagramma `<g>`, altrimenti la chitarra li suona due volte. In un diagramma `-` è una corda che non si suona e `x` è un colpo stoppato e percussivo: un accordo di D con corde a vuoto è `{--0232}`, non `{xx0232}`.

### Breve lista di controllo

1. Una riga di impostazioni con tempo, metro e tonalità; le tonalità minori finiscono in `m`.
2. Ogni riga di musica inizia con il suo tag di pentagramma; `<p>`, `<guitar>` e `<drum>` stanno da soli sulla loro riga.
3. Ogni battuta di ogni pentagramma corrisponde al metro e tutti i pentagrammi di un sistema hanno lo stesso numero di battute.
4. Il basso e la mano sinistra usano `8` o `88`; le voci mantengono ordine ed estensione.
5. Nelle tonalità minori `3b`, `6b` e `7b` per la scala minore naturale; `7` solo per la sensibile.
6. Il testo cantato coincide con le note, battuta per battuta.

---

Grammatica di TonalScript © 2026 progetto TonalScript. Questo documento è distribuito con licenza [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Puoi condividerlo e adattarlo, anche a fini commerciali, citando la fonte. La licenza non si estende ai nomi "TonalScript" e "TonalPad".
