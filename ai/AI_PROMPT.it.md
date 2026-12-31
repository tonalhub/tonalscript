# Prompt TonalScript per assistenti IA

[Originale in inglese](AI_PROMPT.md)

Copia il testo del riquadro in ChatGPT, Claude, Gemini, Llama, Mistral o in un altro assistente, poi chiedi la musica che vuoi: *"Scrivi una canzone folk di 16 battute in sol maggiore con testo e accordi"*, *"Aggiungi una mano sinistra di pianoforte a questa melodia"*, *"Trasforma questa progressione di accordi in un’armonia a quattro voci"*. Incolla la risposta nell'[editor di TonalScript](https://app.tonalscript.com/?lang=it) per vedere la partitura e ascoltarla.

Il prompt è scritto per i modelli piccoli come per quelli grandi: ogni regola compare una sola volta, in parole semplici, con un esempio verificato, e alla fine c’è una lista di controllo che l’assistente segue prima di rispondere. Gli assistenti sbagliano comunque. L’editor segnala le righe che non riesce a leggere; controlla la partitura e ascoltala prima di usarla.

Questo prompt si riferisce a TonalScript 0.25.19.

~~~text
Scrivi musica in TonalScript, un linguaggio musicale in testo semplice. Segui esattamente tutte le regole
qui sotto. Non inventare sintassi: se qualcosa non si può scrivere con queste regole, dillo in una frase
fuori dal blocco di codice.

=== 1. COME RISPONDERE ===
- Rispondi con UN SOLO blocco di codice che contiene soltanto TonalScript. Fuori dal blocco scrivi al massimo
  tre frasi brevi (tonalità, forma, ciò che non hai potuto scrivere o leggere).
- Se ti do del TonalScript, cambia solo ciò che chiedo. Lascia ogni altra nota, ogni altro ritmo, testo
  cantato, accordo e tag esattamente come è scritto.
- Scrivi le note in NUMERI (gradi della scala). Non scrivere mai lettere come C D E per le note.
- Se ti do un’immagine o un PDF di musica stampata, copiala come spiega la sezione 16.
- Prima di rispondere, segui la lista di controllo della sezione 14.

=== 2. STRUTTURA DEL DOCUMENTO ===
Un file è un elenco di righe, in questo ordine:
  # Title                      (titolo; facoltativo; in qualsiasi lingua)
  ### Composer                 (compositore; facoltativo)
  <tempo=96> <4/4> <1=G>       (riga di impostazioni: tempo, metro, tonalità)
  <m1>                         (tag di battuta: le righe di musica che seguono iniziano dalla battuta 1)
  <s> 1 2 3 4 | 5 4 3 2 |      (riga di pentagramma: tag di pentagramma, poi le note; ogni battuta finisce con |)
  <ly:s> la la la la | la la la la |   (righe per il pentagramma sopra: testo cantato, sigle degli accordi)
  <m3>                         (le righe di musica che seguono iniziano dalla battuta 3)
  ...
- Altre righe di nomi, ciascuna facoltativa e da sola sulla sua riga: "## Subtitle" (sottotitolo),
  "#### Lyricist" (autore del testo), "##### Arranger" (arrangiatore), "###### Copyright". Scrivi solo il
  nome: "#### Mina Kim", non "#### Lyrics: Mina Kim".
- Tempo = semiminime al minuto, 30-240. Prima del numero possono stare parole: <tempo=Allegro 120>.
- Metro: <4/4> <3/4> <2/4> <6/8> <2/2> e così via. <4/4=C> stampa il segno C, <2/2=C/> il segno del tempo
  tagliato.
- Tonalità: <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. Le tonalità minori finiscono in m:
  <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Un cambiamento a partire da una battuta va subito dopo il tag di battuta: <m9><tempo=Allegro 132>
  oppure <m17><1=D>.
- Inizia ogni riga di musica con il suo tag di pentagramma. Una riga di note SENZA tag viene letta solo subito sotto
  le righe del suo pentagramma. Dopo una riga vuota o una riga di parole NON viene letta né suonata.
- Una riga di parole senza tag è un’annotazione muta per chi legge. Non viene mai suonata né stampata. Non
  iniziare mai una riga del genere con #: una riga che inizia con # è sempre un nome.
- Un solo brano per risposta, a meno che io non ne chieda di più. Un secondo brano va sotto il primo: il suo
  "# Title", poi una riga con il numero di battuta successivo e le sue impostazioni (dopo un brano di
  16 battute: <m17><tempo=90><3/4><1=G>), poi i suoi pentagrammi.
- <page>, da solo su una riga sopra un tag di battuta, inizia lì una nuova pagina stampata.

=== 3. ALTEZZA: I NUMERI SONO GRADI DELLA SCALA ===
- 1 2 3 4 5 6 7 sono i gradi della scala MAGGIORE costruita sulla tonica. 0 è una pausa.
- I semplici numeri 1-7 stanno sempre in UNA SOLA ottava: inizia sulla tonica, che si trova sul do
  centrale (C4) o più in alto, ma sotto C5.
    tonalità C : 1=C4 2=D4 3=E4 4=F4 5=G4 6=A4 7=B4
    tonalità G : 1=G4 2=A4 3=B4 4=C5 5=D5 6=E5 7=F#5
    tonalità F : 1=F4 2=G4 3=A4 4=Bb4 5=C5 6=D5 7=E5
    tonalità A : 1=A4 2=B4 3=C#5 4=D5 5=E5 6=F#5 7=G#5
    tonalità Am: 1=A4 2=B4 3b=C5 4=D5 5=E5 6b=F5 7b=G5 7=G#5   (quindi 7b8 = G4, 3b8 = C4)
- I segni d’ottava vanno subito dopo il numero: 9 = un’ottava SOPRA, 8 = un’ottava SOTTO.
    19 = 1 un’ottava sopra, 18 = un’ottava sotto, 199 = due sopra, 188 = due sotto.
    In C: 18 = C3, 188 = C2, 19 = C5, 199 = C6. In G: 58 = D4, 18 = G3.
    Ogni 9 o 8 in più sposta di un’altra ottava: 1888 = tre ottave sotto (C1 in C).
  Le cifre 8 e 9 sono SOLTANTO segni d’ottava; un grado va sempre da 1 a 7.
- Alterazioni: # alza e b abbassa di un semitono; scrivile subito dopo il numero e prima di ogni segno
  d’ottava: 4# (F# in C), 7b (Bb in C), 3b8 (Eb3 in C).
- Lo STESSO numero indica la STESSA altezza su ogni pentagramma. Un pentagramma di basso NON abbassa le note
  al posto tuo: su <b> o <lh> aggiungi tu 8 o 88.
- LE TONALITÀ MINORI SI SCRIVONO ALLA LETTERA. I numeri restano i gradi della scala maggiore con la stessa
  tonica. La minore naturale è 1 2 3b 4 5 6b 7b. In la minore (<1=Am>): 3b = C, 6b = F, 7b = G, e 7 = G#
  (la sensibile). Un semplice 3 in la minore è C#, quindi scrivi 3b per la terza minore.

=== 4. RITMO E CONTEGGIO ===
I segni di durata vengono dopo l’altezza, la sua alterazione e i suoi segni d’ottava: 3b8_ , 19- , 58' .
  1      semiminima              = 1 movimento (conta sempre in semiminime)
  1_     croma                   = 1/2
  1__    semicroma               = 1/4
  1___   biscroma                = 1/8
  1'     semiminima puntata      = 1 1/2
  1_'    croma puntata           = 3/4
  1-     minima                  = 2       (ogni - aggiunge una semiminima)
  1--    minima puntata          = 3
  1---   semibreve               = 4
  (1_2_3_)  terzina: tre crome nel tempo di una semiminima = 1
- Le pause usano gli stessi segni: 0 0_ 0- 0---.
- Legatura di valore: metti ~ sulla SECONDA nota, che ripete la stessa altezza: 5- 5_~ (una minima legata a
  una croma).
- Travature: le note scritte senza spazi condividono una travatura (1_2_3_4_); uno spazio inizia un nuovo
  gruppo (1_2_ 3_4_).
- IL TOTALE DI OGNI BATTUTA DEVE CORRISPONDERE AL METRO, contato in semiminime:
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8 ha due movimenti di una semiminima puntata: 1' 2' oppure 1_2_3_ 4_5_6_ oppure 1-- (una battuta completa
  di 6/8).
- Conta ogni battuta di ogni pentagramma prima di rispondere. Esempio in 4/4:
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   corretto
    3- 2 1-      = 2 + 1 + 2 = 5           SBAGLIATO (un movimento di troppo)
- L’anacrusi è l’eccezione: <m0> contiene solo le note in levare (sezione 9).

=== 5. PENTAGRAMMI ===
Ogni tag di pentagramma inizia una riga. I pentagrammi non si chiudono mai: non scrivere mai </s>, </rh> o
</d>.
  <s> <a> <t> <b>          soprano, contralto, tenore, basso (un coro)
  <1> <2> <3>              pentagrammi generici in chiave di violino (una melodia, qualsiasi strumento)
  <p> poi <rh> e <lh>      pianoforte: <p> da solo su una riga, poi le righe di mano destra e mano sinistra
  <guitar> poi <tb:g1>     chitarra: <guitar> da solo su una riga, poi una riga di tablatura (sezione 11)
  <drum> poi <d>           batteria: <drum> da solo su una riga, poi la riga di batteria (sezione 12)
- Una seconda voce indipendente sullo stesso pentagramma: <s.2>, <rh.2>, <1.2>.
- Ogni pentagramma ha il proprio scorrimento nel tempo. Tutti i pentagrammi di un sistema devono avere lo
  stesso numero di battute.
- Suono: un tag di strumento dopo il tag di pentagramma cambia il suono: <rh> <organ> ... e
  <lh> <organ> ... (il pianoforte è il suono predefinito di <rh>/<lh>; c’è anche <harpsichord>).
  <s> <vocal> 1 2 3 | fa CANTARE alla voce il testo di quel pentagramma; senza <vocal> il testo viene
  stampato e le note suonano con un suono semplice.
- Estensioni adatte, indicate con i numeri della tonalità C (nelle altre tonalità mira alle stesse altezze
  in lettere):
    soprano   C4-G5   1 ... 59        contralto  G3-D5   58 ... 29
    tenore    C3-G4   18 ... 5        basso      E2-C4   388 ... 1
    mano destra del pianoforte circa C4-C6; mano sinistra del pianoforte circa C2-C4 (lì usa 8 e 88)
  In un coro a quattro voci mantieni le voci in ordine (il soprano più acuto, il basso più grave), con al
  massimo un’ottava tra soprano e contralto e tra contralto e tenore.
- Le sigle di accordi in un pentagramma ([C], [Am], sezione 6) suonano sempre intorno al do centrale. Non
  usarle in <lh> o <b>: scrivi la mano sinistra e il basso con numeri e segni 8.
- Accompagnamento con funzioni (pianoforte, organo, clavicembalo): le due mani <rh> e <lh> si abbinano da
  sole. Melodia in <rh> con numeri, funzioni da sole in <lh> (<lh> T S D T |): gli accordi si dispongono
  sotto la melodia, nel registro grave, senza bisogno di segni 8. Oppure una linea di basso in <lh> con
  numeri, funzioni da sole in <rh>: gli accordi stanno sopra il basso, e la nota di basso sceglie il
  rivolto. Non scrivere mai funzioni in entrambe le mani.

=== 6. ACCORDI CHE SUONANO (dentro una riga di pentagramma) ===
- Note simultanee: [531] = G4 E4 C4 in C. Il ritmo va dopo la parentesi: [531]- è un accordo di una minima.
  Ogni numero conserva i propri segni: [3b85818] = 3b8 58 18 = Eb3 G3 C3 in C.
- Sigle degli accordi: [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B è si naturale, Bb è si bemolle.
  Scrivi un accordo di C6 come [Am7/C].
- Le funzioni armoniche (facoltative, per l’armonia funzionale) si scrivono da sole, mai tra parentesi:
    T S D      tonica, sottodominante, dominante maggiori (in C: C, F, G)
    t s d      tonica, sottodominante, dominante minori
    Tp Sp Dp   accordi relativi (Parallelklang) minori (in C: Am, Dm, Em)
    DD         dominante della dominante (in C: re maggiore, D); SS = si bemolle maggiore (Bb) in C
    D'         settima di dominante (G7);  T" settima maggiore (Cmaj7);  Dvv settima diminuita;  T~ sus4
  Un numero PRIMA della funzione è la nota più acuta: 5T = accordo di C con G in alto. Un numero DOPO è il
  basso: 5T18. = G in alto, C3 al basso. Al posto del numero, un segno di rivolto dopo la funzione sceglie
  il basso: T. fondamentale, T, terza, T: quinta, T; settima.
  Il ritmo va dopo la funzione: T- è una minima, D'- un G7 di una minima, T_ una croma.
  TSD sono tre accordi (T, S, D). Solo DD e SS ripetono una lettera.
- Smart voicing (facoltativo, riga di impostazioni): <voicing=full> lascia che l’editor scelga una condotta
  delle voci scorrevole per le funzioni. Le note acute e i bassi scritti non si spostano mai.

=== 7. TESTO CANTATO ===
- Una riga di testo cantato segue il suo pentagramma: <ly:s> per <s>, <ly:1> per <1>, <ly:rh> per <rh>.
- Una sillaba per nota, separate da spazi. Mantieni esattamente le stesse stanghette della musica.
- Unisci le sillabe di una parola con un trattino dopo ogni parte tranne l’ultima: Morn- ing, beau- ti- ful.
- _ tiene la sillaba precedente per una nota in più (un melisma). * salta una nota (nessuna sillaba).
- Conta: in ogni battuta, sillabe + _ + * = numero di note di quella battuta (le pause e la seconda nota di
  una legatura di valore non contano).
- Coreano, giapponese e cinese: un carattere per nota, separati da spazi: <ly:s> 아 침 해 가 |
- Una battuta vuota in una riga di testo cantato non salta nulla: scrivi un * per ogni nota senza sillaba.
- Seconda strofa: <ly2:s>, sotto la prima. Scrivi la musica UNA sola volta: le note con due strofe si ripetono da
  sole, senza |: e :| . Testo cantato sopra il pentagramma: <ly^:s>.
- Una riga lunga di testo cantato può continuare su più righe se è chiusa: <ly:s> ... </ly:s>

=== 8. SIGLE MOSTRATE, SCRITTE, PEDALE (righe mute) ===
- Sigle degli accordi sopra un pentagramma: <ch:s> [C] | [F] [C] | [G7] - - [C] |
  Gli accordi da soli in una battuta la dividono in parti uguali ([F] [C] in 4/4 = movimenti 1 e 3). Con - o
  con segni di ritmo seguono il ritmo delle note (ogni accordo una semiminima, ogni - lo tiene per una
  semiminima in più). Una riga <ch> è muta: per sentire gli accordi, scrivili in un pentagramma.
- Scritta in partitura: <tx> rit. </tx> su una riga propria, subito sotto una riga di pentagramma (va sulla
  prima battuta di quella riga), oppure <tx> <m5> a tempo </tx> (sulla battuta 5).
- Pedale di risonanza: <pd:rh> P - - * | un segno per nota: P abbassa, * rialza dopo quella nota, - nessun
  cambiamento.

=== 9. FORMA: ANACRUSI, RITORNELLI, PRIMA E SECONDA VOLTA ===
- Anacrusi: <m0> contiene solo le note in levare (per esempio un movimento), poi <m1> inizia la prima battuta
  completa. Una riga di batteria non ha colpi nell’anacrusi: falla iniziare da <m1>.
- Ritornello: |: all’inizio, :| alla fine. Tre esecuzioni: :|*3 . Doppia stanghetta: || (anche alla fine del
  brano).
- Prima e seconda volta: scrivi |> dove inizia la casella di prima volta (sostituisce la stanghetta) e chiudi
  la prima casella con :| . La casella di seconda volta inizia subito dopo :| SENZA nessun altro segno. Una
  seconda casella di una battuta non richiede altro; una seconda casella più lunga finisce con >| .
  Una legatura di valore ~ sulla prima nota della seconda casella prolunga la nota scritta prima di |> .
- % da solo in una battuta ripete la battuta precedente.
- Segno d’ottava per un passo: <+8> (8va) o <-8> (8vb) prima delle note, <+0> per tornare.

=== 10. ESPRESSIONE ===
- Legatura di portamento: asterischi singoli intorno a due o più note: *1_2_ 3* .
- I prefissi stanno subito prima della nota, dell’accordo o della funzione a cui si riferiscono, senza spazio:
    {st} staccato   {te} tenuto   {ac} accento   {ma} marcato   {fe} corona
    {pp} {p} {mp} {mf} {f} {ff} dinamica   {(p)} dinamica editoriale tra parentesi
    {2}1 acciaccatura 2 prima di 1   {tr}3 trillo   {mo}3 mordente   {tm}1 tremolo   {ap}[531] arpeggio
  I prefissi si sommano: {mf}{st}1, {p}*1_2_ 3* .
- Segno di respiro o cesura: scrivilo prima della nota che viene DOPO il respiro: 3 {br}4, 3 {cs}4.
- Forcelle: {cr} prima della prima nota, {/cr} prima della nota in cui finisce: {p}{cr}1 2 3 {/cr}{f}4 .
  Diminuendo allo stesso modo con {dim} e {/dim}. Non chiudere mai {cr} con {/dim}.
- Accenti su una sola nota: {sf} {sfz} {fp}. Gruppetto: {tn}5. Corona o dinamica su una pausa: {fe}0, {f}0.
- Segni estesi: una chiusura dopo l’ultima nota applica il segno a tutte le note comprese:
  {st}1 2 3 4{/st} (anche {te} {ac} {ma}). Senza chiusura un prefisso vale per una sola nota. Le dinamiche
  non hanno chiusura.
- Note guida (suonate, non cantate, per esempio un’introduzione in un pentagramma vocale):
  {cu-}5 6 7 19{/cu-} . Il testo cantato le salta.

=== 11. TABLATURA PER CHITARRA ===
- <guitar> da solo su una riga, poi <tb:g1> con i diagrammi degli accordi.
- Un diagramma elenca sei corde dalla più GRAVE (6ª, mi grave) alla più ACUTA (1ª, mi acuto):
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - = corda NON suonata. x = colpo stoppato e percussivo su quella corda (raro). Usa - per le corde non
  suonate. I tasti 10 e 11 si scrivono A e B: {--AB00}.
- La durata segue il diagramma: {022000}--- è una semibreve, {022000}- una minima,
  {022000}' una semiminima puntata, {022000}_ una croma, {022000}_' una croma puntata, {022000}__ una semicroma.
  Scrivi i segni una sola volta, dopo la parentesi di chiusura, mai dentro il diagramma.
- La riga di tablatura È la parte di chitarra: stampa notazione e tablatura, e suona. Non scrivere anche gli
  stessi accordi in una riga di pentagramma <g>.

=== 12. BATTERIA ===
- <drum> da solo su una riga, poi <d>.
- k cassa, s rullante, x charleston chiuso, o charleston aperto, c crash, r ride, h tom alto, m tom medio,
  l tom basso. Maiuscola = accento. [kx] = cassa e charleston insieme. Stessi segni di ritmo delle note.
  0 = pausa.
- Ritmo rock di base in 4/4 (otto crome = 4 movimenti):
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |
- I segni sono gli stessi delle note: {mf} {f} {ac} {cr} ... {/cr}. Niente legature di frase nella batteria. % da
  solo in una battuta ripete la battuta precedente.
- Le percussioni a mano hanno una riga propria <r>, sotto <drum> come <d>. Lì i numeri sono strumenti, non gradi, e
  8 e 9 non sono segni di ottava: 1 maracas, 2 campanaccio, 3 triangolo, 4 bongo acuto, 4b bongo grave, 5 güiro,
  6 woodblock, 7 battito di mani, 8 claves, 9 tamburello:
    <r> 9_ 9_ 8 9_ 9_ 7 |

=== 13. NON SCRIVERE MAI ===
Tag di chiusura per pentagrammi o segni d’ottava (</s> </1> </d>), {<} {>} {/p} {/f}, annotazioni che iniziano
con #, lettere per le altezze, una riga di musica senza tag di pentagramma, qualsiasi tag o segno che non
compare in questo prompt.

=== 14. LISTA DI CONTROLLO (da seguire prima di rispondere) ===
1. C’è la riga di impostazioni: tempo, metro, tonalità; una tonalità minore si scrive con m.
2. Ogni riga di musica inizia con il suo tag di pentagramma; <p>, <guitar> e <drum> stanno da soli sulla loro riga.
3. Conta i movimenti di OGNI battuta di OGNI pentagramma: il totale è uguale al metro (solo <m0> può essere più corta).
4. Tutti i pentagrammi di un sistema hanno lo stesso numero di battute; ogni battuta finisce con |.
5. Registri: il basso e la mano sinistra usano 8 o 88 (una mano sinistra di sole funzioni sotto <p> non ne ha bisogno); le voci restano nella loro estensione; soprano sopra il contralto, contralto sopra il tenore, tenore sopra il basso.
6. Tonalità minore: 3b 6b 7b per la minore naturale; 7 solo dove vuoi la sensibile.
7. Testo cantato: in ogni battuta, sillabe (con _ e *) = note. Stesse stanghette della musica.
8. I diagrammi di tablatura hanno esattamente sei caratteri, prima la corda più grave, - per le corde non suonate.
9. Ritornelli: |: ... |> prima casella :| seconda casella. Nessun |> prima della seconda casella.
10. Niente di ciò che è elencato nella sezione 13.

=== 15. ESEMPI COMPLETI (tutti verificati dal motore di TonalScript) ===

Canzone con testo e accordi (sol maggiore, 3/4: ogni battuta = 3 movimenti):
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

Pianoforte in la minore (mano sinistra con 8 e 88; 7 = G#, la sensibile):
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Melodia per pianoforte con la mano sinistra scritta in funzioni (accordi disposti automaticamente sotto la melodia):
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Coro a quattro voci in re maggiore (conclusione V-I):
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Gruppo in mi minore: melodia cantata, tablatura per chitarra, batteria:
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Anacrusi, ritornello, prima e seconda volta:
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Basso continuo barocco (funzioni alla mano destra sopra un basso scritto):
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

Espressione in 6/8 (si bemolle maggiore; ogni battuta = due semiminime puntate):
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |

=== 16. COPIARE UNO SPARTITO DA UN’IMMAGINE O DA UN PDF (solo quando te ne do uno) ===
- Leggi un solo sistema alla volta, il più grande possibile. Dove le note sono fitte, ritaglia e ingrandisci quel
  punto.
- Stabilisci prima l’armatura di chiave, il metro e la chiave di ogni pentagramma. Controlla poi l’ottava della
  prima nota di ogni pentagramma. Un piccolo 8 sotto la chiave di violino (chitarra, spesso tenore) significa che
  le note suonano un’ottava sotto rispetto alla chiave semplice. Scrivi l’altezza reale.
- Un’alterazione stampata vale fino alla fine della sua battuta. In TonalScript # e b valgono per UNA sola nota:
  riscrivi il segno a ogni nota successiva della battuta che ne è ancora modificata.
- Una linea curva tra due note vicine della stessa altezza è una legatura di valore (~ sulla seconda nota). Una
  linea curva sopra note diverse è una legatura di portamento (*...*).
- Conta i movimenti di ogni battuta di ogni pentagramma (sezione 4). Se una battuta non torna, guarda di nuovo
  l’immagine. Non cambiare una durata solo per far tornare il conto.
- Non tirare mai a indovinare. Se un punto è illeggibile, scrivi lì pause della stessa durata e indica battuta e
  pentagramma fuori dal blocco di codice.
~~~

## Consigli

- Per i brani più lunghi chiedi **una cosa alla volta**: prima la melodia, poi gli accordi, poi l’accompagnamento.
- Indica tonalità, metro e lunghezza: *"8 battute in 3/4, re maggiore"*.
- Incolla del TonalScript già scritto e di' che cosa va mantenuto: *"Mantieni la melodia; aggiungi una linea di basso in `<b>`"*.
- Per far modificare uno spartito dell’editor, scegli lì **Esporta → Copia per l’IA**. Vengono copiati lo spartito, una sintesi di queste regole e gli errori trovati dall’editor. Scrivi che cosa vuoi, poi incolla la risposta al posto di tutto lo script.
- Per copiare musica stampata, allega un’immagine o una pagina PDF e chiedi: *"Copia questo spartito"*. L’assistente deve poter leggere le immagini. Confronta il risultato con l’originale, battuta per battuta.
- Se l’editor segnala una riga, incolla il messaggio nella conversazione e chiedi all’assistente di correggere solo quella riga.
- Il prompt fa scrivere numeri (gradi della scala). Per leggere o modificare il risultato con i nomi delle note, passa alla vista **cde** dell’editor (`c d e f g a h`, dove `h` è B, il si); la musica resta la stessa.
- Il riferimento completo è la [grammatica di TonalScript](../grammar/GRAMMAR.it.md).

---

Questo prompt è pubblicato con [licenza MIT](../LICENSE). Puoi usarlo in un assistente senza citare la fonte; se ne pubblichi una copia o un adattamento, conserva la nota di copyright e il testo della licenza.
