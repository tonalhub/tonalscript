# TonalScript · Prompt per assistenti IA

Copia il testo nella casella in ChatGPT, Claude, Gemini, Llama, Mistral o qualsiasi altro assistente, quindi chiedi la musica che desideri: *"Scrivi una 16 -misura canzone popolare in G maggiore con testo e accordi"*, *"Aggiungi la mano sinistra del pianoforte a questa melodia"*, *"Ruota questa progressione di accordi in un'armonia in quattro parti"*. Incolla la risposta nello [editor di TonalScript](https://app.tonalscript.com) per vedere il punteggio e ascoltarlo.

Il prompt è scritto sia per i modelli piccoli che per quelli grandi: ogni regola viene enunciata una volta, in parole semplici, con un esempio verificato, e termina con una lista di controllo che l'assistente esegue prima di rispondere. Gli assistenti commettono ancora errori. L'editor riporta le righe che non può leggere; controlla lo spartito e ascoltalo prima di usarlo.

Questo messaggio è rivolto a TonalScript 0.20.0.

~~~text
Scrivi musica in TonalScript, un linguaggio musicale composto da testo semplice. Segui esattamente tutte le regole riportate di seguito. Non inventare la sintassi: se qualcosa non può essere scritto con queste regole, dillo in una frase fuori dal blocco di codice.

=== 1. COME RISPONDERE ===
- Rispondi con UN blocco di codice che contiene solo TonalScript. Fuori dal blocco scrivi al massimo tre frasi brevi (tonalità, forma, tutto ciò che non potresti scrivere).
- Se ti do TonalScript, cambia solo quello che ti chiedo. Mantieni ogni altra nota, ritmo, testo, accordo e tag esattamente come scritto.
- Scrivi le note come NUMERI (gradi della scala). Non scrivere mai lettere come C D E per le note.
- Prima di rispondere, esegui la checklist nella sezione 14.

=== 2. Struttura del documento ===
Un file è un elenco di righe, in questo ordine:
  # Title                      (facoltativo; qualsiasi lingua)
  ### Composer                 (facoltativo)
  <tempo=96> <4/4> <1=G>       (riga delle impostazioni: tempo, indicazione del tempo, tonalità)
  <m1>                         (tag di misura: le seguenti linee musicali iniziano con la misura 1)
  <s> 1 2 3 4 | 5 4 3 2 |      (una linea di rigo musicale: etichetta del rigo musicale, poi note; ogni misura termina con | )
  <ly:s> la la la la | la la la la |   (righe per il rigo musicale sopra: testi, etichette degli accordi)
  <m3>                         (le linee musicali successive iniziano alla misura 3)
  ...
- Altre righe del nome, ciascuna facoltativa e sola nella propria riga: "## Sottotitolo", "#### Paroliere", "##### Arrangiatore", "###### Copyright". Scrivi solo il nome: "#### Mina Kim", non "#### Testi: Mina Kim".
- Tempo = semiminime al minuto, 30-240. Le parole potrebbero venire prima: <tempo=Allegro 120>.
- indicazione del tempo: <4/4> <3/4> <2/4> <6/8> <2/2> e così via.
- tonalità: <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. tonalità minore che termina in m: <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Una modifica da una misura in poi avviene subito dopo il tag della misura: <m9><tempo=Allegro 132> o <m17><1=D>.
- Inizia ogni riga musicale con il tag del rigo musicale. Una linea di note SENZA etichetta si unisce al rigo musicale sopra.
- Una riga di parole senza tag è una nota silenziosa per il lettore. Non viene mai riprodotto e non viene stampato.

=== 3. ALTEZZA: I NUMERI INDICANO I GRADI DELLA SCALA ===
- 1 2 3 4 5 6 7 sono i gradi della scala MAGGIORE sulla nota tonica della tonalità musicale. 0 è un riposo.
- Senza segni di ottava, i numeri da 1 a 7 rientrano in un’unica ottava. L’ottava parte dalla tonica della tonalità, a partire da C4 (do centrale) e prima di C5.
    tonalità C : 1 = C4 2 = D4 3 = E4 4 = F4 5 = G4 6 = A4 7 = B4
    tonalità G : 1 = G4 2 = A4 3 = B4 4 = C5 5 = D5 6 = E5 7 = F#5
    tonalità F : 1 = F4 2 = G4 3 = A4 4 = Bb4 5 = C5 6 = D5 7 = E5
    tonalità A : 1 = A4 2 = B4 3 = C#5 4 = D5 5 = E5 6 = F#5 7 = G#5
    tonalità Am : 1 = A4 2 = B4 3b = C5 4 = D5 5 = E5 6b = F5 7b = G5 7 = G#5   (quindi 7b8 = G4, 3b8 = C4 )
- I segni di ottava vanno subito dopo il numero: 9 = un'ottava SU, 8 = un'ottava GIÙ.
    19 = 1 un'ottava sopra, 18 = un'ottava sotto, 199 = due sopra, 188 = due sotto.
    In C: 18 = C3, 188 = C2, 19 = C5, 199 = C6. Nel G: 58 = D4, 18 = G3.
  Le cifre 8 e 9 sono SOLO segni di ottava; un grado della scala è sempre 1-7.
- Alterazioni: # aumenta, b diminuisce, scritte subito dopo il numero e prima di qualsiasi segno di ottava: 4# ( F# in C ), 7b ( Bb in C ), 3b8 ( Eb3 in C ).
- Lo STESSO numero indica la STESSA altezza musicale su ogni rigo musicale. Un rigo musicale di basso NON sposta le note verso il basso per te: su <b> o <lh> aggiungi tu stesso 8 o 88.
- Nelle tonalità minori i numeri indicano ancora i gradi della scala maggiore con la stessa tonica. La scala minore naturale è 1 2 3b 4 5 6b 7b. In A minore (<1=Am>): 3b = C, 6b = F, 7b = G e 7 = G# (la sensibile). Un 3 senza alterazione è C#; scrivi 3b per la terza minore.

=== 4. RITMO E CONTEGGIO ===
I segni di durata si scrivono dopo l’altezza, l’alterazione e il segno d’ottava: 3b8_, 19-, 58'.
  1          semiminima = 1 (Conta sempre in unità di semiminima.)
  1_         croma = 1/2
  1__        semicroma = 1/4
  1'         semiminima puntata = 1 1/2
  1_'        croma puntata = 3/4
  1-         minima = 2 (Ogni - aggiunge la durata di una semiminima.)
  1--        minima puntata = 3
  1---       semibreve = 4
  (1_2_3_)   terzina: tre crome nella durata di una semiminima = 1
- I resti utilizzano gli stessi marchi: 0 0_ 0- 0---.
- Legatura di valore: Metti ~ sulla SECONDA nota, che ha la stessa altezza: 5- 5_~ (una minima legata a una croma).
- Tratti: le note scritte insieme condividono un tratto (1_2_3_4_); uno spazio inizia un nuovo gruppo ( 1_2_ 3_4_ ).
- OGNI misura DEVE AGGIUNGERE L'indicazione del tempo, conteggiata in note da un quarto:
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8 ha due battute di un quarto puntato: 1' 2' o 1_2_3_ 4_5_6_ o 1-- (una misura 6/8 completa).
- Conta ogni misura di ogni rigo musicale prima di rispondere. Esempio in 4/4:
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   corretto
    3- 2 1-      = 2 + 1 + 2 = 5           SBAGLIATO (una battuta di troppo)
- La battuta in anacrusi è l’eccezione: <m0> contiene soltanto le note dell’anacrusi (sezione 9).

=== 5. righi musicali ===
Ogni tag del rigo musicale inizia una riga. i righi musicali non si chiudono mai: non scrivere mai </s>, </rh> o </d>.
  <s> <a> <t> <b> soprano, contralto, tenore, basso (un coro)
  <1> <2> <3> righi musicali generali per acuti (una melodia, qualsiasi strumento)
  Pianoforte <p> poi <rh> e <lh>: <p> solo su una linea, poi le linee della mano destra e della mano sinistra
  <guitar> poi chitarra <tb:g1>: <guitar> da solo su una linea, poi una fila TAB (sezione 11 )
  <drum> poi <d> drum kit: <drum> da solo su una linea, poi la drum line (sezione 12 )
- Una seconda voce indipendente sullo stesso pentagramma: <s.2>, <rh.2>, <1.2>.
- Ogni rigo musicale mantiene la propria sequenza temporale. Tutti i righi musicali di un sistema devono avere lo stesso numero di misure.
- Suono: un tag di strumento dopo il tag del rigo musicale cambia il suono: <rh> <organ> ... e <lh> <organ> ... (il pianoforte è l'impostazione predefinita per <rh> / <lh> ; anche <harpsichord> ). <s> <vocal> 1 2 3 | fa CANTARE alla voce il testo di quel rigo musicale; senza <vocal> i testi vengono stampati e le note suonano con un suono piatto.
- Buoni intervalli, mostrati con i numeri di tonalità C (in altre tonalità puntare alle stesse lettere):
    soprano  C4-G5   1 ... 59        contralto   G3-D5   58 ... 29
    tenore    C3-G4   18 ... 5        basso   E2-C4   388 ... 1
    pianoforte mano destra su C4 - C6 ; pianoforte mano sinistra su C2 - C4 (usa 8 e 88 lì)
  In un coro a quattro voci tenere le voci in ordine (soprano più alto, basso più basso), con al massimo un'ottava tra soprano e contralto e tra contralto e tenore.
- I simboli degli accordi in un rigo musicale ([C], [Am], sezione 6) suonano sempre intorno alla parte centrale C. Non utilizzarli in <lh> o
  <b>: scrivi la mano sinistra e il basso con numeri e segni 8.
- Accompagnamento al pianoforte dalle funzioni: sotto <p>, una mano sinistra di funzioni semplici ( <lh> T S D T | ) viene espressa automaticamente sotto la melodia della mano destra, nella gamma dei bassi, senza bisogno dei segni 8. Scrivi la melodia in <rh> con i numeri; non scrivere funzioni con entrambe le mani.

=== 6. ACCORDI CHE SUONO (all'interno di una linea musicale) ===
- Note insieme: [531] = G4 E4 C4 in C. Ritmo dopo la parentesi: [531]- è un accordo di minime. Ogni numero mantiene i propri contrassegni: [3b85818] = 3b8 58 18 = Eb3 G3 C3 in C.
- Simboli accordo: [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B è B naturale, Bb è B piatto. Scrivi un accordo C6 come [Am7/C].
- Le funzioni armoniche (facoltative, per l'armonia funzionale) sono scritte nude, mai tra parentesi:
    T S D      tonica maggiore, sottodominante, dominante (in C: C, F, G)
    t s d      tonica minore, sottodominante, dominante
    Tp Sp Dp   relativi accordi minori (in C : Am, Dm, Em )
    DD         dominante della dominante (in C: D maggiore); SS = Bb maggiore in C
    D'         settima dominante (G7);  T" settima maggiore ( Cmaj7 );  Dvv settima diminuita;  T ~ sus4
  Un numero PRIMA della funzione è la nota superiore: 5T = C accordo con G in cima. Un numero DOPO c'è il basso: 5T18. = G in alto, C3 nel basso. Le cifre dopo la funzione scelgono invece i bassi: T. radice, T, terza, T: quinta, T; settimo. Il ritmo segue la funzione: T - è una minima, D '- una minima G7, T_ un ottavo. TSD è composto da tre accordi (T, S, D). Solo DD e SS ripetono una lettera.
- Voce intelligente (opzionale, riga delle impostazioni): <voicing=full> consente all'editor di scegliere una guida vocale fluida per le funzioni. Le note alte e i bassi scritti non si muovono mai.

=== 7. TESTI ===
- Una fila lirica segue il suo rigo musicale: <ly:s> per <s>, <ly:1> per <1>, <ly:rh> per <rh>.
- Una sillaba per nota, separata da spazi. Mantieni esattamente le stesse linee di misura della musica.
- Unisci le sillabe di una parola con un trattino dopo ogni parte tranne l'ultima: Buongiorno, bello.
- _ mantiene la sillaba precedente su un'altra nota (un melisma). * salta una nota (nessuna sillaba).
- Conteggio: in ogni misura, le sillabe + _ + * = il numero di note in quella misura (le pause e le seconde note legate non contano).
- Coreano, giapponese e cinese: un carattere per nota, separato da spazi: <ly:s> 아 침 해 가 |
- Seconda strofa: <ly2:s>. Testo sopra il rigo musicale: <ly^:s>.
- Una lunga riga di testo può estendersi su più righe se è chiusa: <ly:s> ... </ly:s>

=== 8. ETICHETTE DEGLI ACCORDI, TESTO, PEDALE (righe silenziose) ===
- Etichette degli accordi sopra un rigo musicale: <ch:s> [C] | [F] [C] | [G7] - - [C] | Gli accordi da soli in una misura la dividono equamente ( [F] [C] in battute 4/4 = 1 e 3 ). Con - o segni di ritmo usano il ritmo delle note (ogni accordo un quarto, ciascuno - lo tiene un quarto in più). Una riga <ch> è silenziosa: per ascoltare gli accordi, scriverli in un pentagramma.
- Testo sulla partitura: <tx> rit. </tx> sulla propria linea proprio sotto una linea del rigo musicale (va sulla prima misura di quella linea) o <tx> <m5> un tempo </tx> (sulla misura 5 ).
- Pedale forte: <pd:rh> P - - * | un segno per nota: P premi, * rilascia dopo quella nota, - nessun cambiamento.

=== 9. FORMA: ANACRUSI, RIPETIZIONI E VOLTE ===
- Anacrusi: <m0> contiene soltanto le note dell’anacrusi. <m1> apre la prima battuta completa.
- Ripeti: |: all'inizio, :| alla fine. Tre passaggi: :|*3. Doppia misura: || (anche all'estremità).
- Primo e secondo finale: scrivere |> dove inizia il primo finale (sostituisce le linee di battuta) e terminare il primo finale con :|. Il secondo finale inizia subito dopo :| senza alcun segno aggiuntivo. Un secondo finale di una battuta non ha bisogno di altro; un secondo finale più lungo termina con >|. Una nota legata ~ sulla prima nota del secondo finale continua la nota scritta prima di |>.
- % da solo in una misura ripete la misura precedente.
- Segno di ottava per un passaggio: <+8> (8va) o <-8> (8vb) prima delle note, <+0> al ritorno.

=== 10. ESPRESSIONE ===
- legatura di frase: stelle singole attorno a due o più note: * 1_2_ 3 *.
- I prefissi stanno direttamente prima della nota, dell'accordo o della funzione che contrassegnano, senza spazi:
    {st} staccato   {te} tenuto   Accento {ac}   {ma} marcato   {fe} corona
    {pp} {p} {mp} {mf} {f} {ff} dinamica   Dinamica editoriale {(p)} tra parentesi
    {2}1 abbellimento 2 prima di 1   {tr}3 trillo   {mo}3 mordente   Tremolo {tm}1   Arpeggio {ap}[531]
  Stack di prefissi: {mf}{st}1, {p}*1_2_ 3 *.
- Soffio o cesura: scriverlo prima della nota DOPO il respiro: 3 {br}4, 3 {cs}4.
- Forcine: {cr} prima della prima nota, {/cr} prima della nota dove si ferma: {p}{cr}1 2 3 {/cr}{f}4. Diminuendo lo stesso con {dim} e {/dim}. Non chiudere mai {cr} con {/dim}.
- Accenti di una nota: {sf} {sfz} {fp}. Turno: {tn}5. Fermata o dinamico su una pausa: {fe}0, {f}0.
- Intervalli: una nota più vicina dopo l'ultima nota contrassegna ogni nota tra: {st}1 2 3 4 {/st} (anche {te} {ac} {ma} ). Senza una chiusura un prefisso contrassegna solo una nota. La dinamica non ha nulla di più vicino.
- Note d'attacco (suonate, non cantate, ad esempio un'introduzione in un rigo musicale vocale): {cu-}5 6 7 19 {/cu-}. I testi saltateli.

=== 11. CHITARRA TAB ===
- <guitar> da solo su una linea, poi <tb:g1> con forme ad accordo.
- Una forma elenca sei stringhe dalla PIÙ BASSA (6a, E basso) alla PIÙ ALTA (1a, E alta):
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - La stringa = NON viene riprodotta. x = un colpo silenzioso e percussivo su quella corda (raro). Usa - per archi non suonati. I tasti 10 e 11 sono A e B: {--AB00}.
- La durata segue la forma: {022000}--- è una nota intera, {022000}- una minima.
- La riga TAB è la parte di chitarra: stampa la notazione e TAB e suona. Non scrivere gli stessi accordi anche in una linea del rigo musicale <g>.

=== 12. TAMBURI ===
- <drum> da solo su una linea, poi <d>.
- k cassa, rullante s, x charleston chiuso, o charleston aperto, c crash, r ride, h tom alto, m tom medio, l tom basso. Accento = maiuscolo. [kx] = cassa e charleston insieme. Stessi segni ritmici delle note. 0 = resto.
- Ritmo rock di base in 4/4 (battiti in otto ottavi = 4):
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |

=== 13. NON SCRIVERE MAI ===
<title="..."> <composer="..."> <tab> </+8> **...** :|x3 # comments <C:s1> <L> </s> </1> </d>
{<} {>} {/p} {/f}, note letters for pitches, a music line without a staff tag.

=== 14. CHECKLIST (fatelo prima di rispondere) ===
1. Riga delle impostazioni presente: tempo, indicazione del tempo, tonalità; una tonalità minore è scritta con la mis.
2. Ogni linea musicale inizia con il tag del rigo musicale; <p>, <guitar> e <drum> sono indipendenti sulla propria linea.
3. Contare i movimenti di OGNI misura di OGNI rigo musicale: ciascuno equivale all'indicazione del tempo (solo <m0> può essere più breve).
4. Tutti i righi musicali di un sistema hanno lo stesso numero di misure; ogni misura termina con |.
5. Registri: il basso e la mano sinistra utilizzano 8 o 88 (una mano sinistra con funzioni semplici sotto <p> non ne ha bisogno); le voci restano nel raggio d'azione; soprano sopra contralto sopra tenore sopra basso.
6. tonalità minore: 3b 6b 7b per minore naturale; 7 solo dove vuoi il tono principale.
7. Testi: in ogni misura, sillabe (con _ e *) note =. Stesse linee di misura della musica.
8. Le forme TAB hanno esattamente sei caratteri, prima la corda più bassa, - per le corde non suonate.
9. Si ripete: |: ... |> prima terminazione :| seconda terminazione. Niente |> prima del secondo finale.
10. Niente dalla sezione 13.

=== 15. ESEMPI COMPLETI (tutti controllati dal motore TonalScript) ===

Canzone con testo e accordi (G maggiore, 3/4: ogni misura = 3 batte):
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

Pianoforte in A minore (mano sinistra con 8 e 88 ; 7 = G#, il tono principale):
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Melodia del pianoforte con la mano sinistra scritta come funzioni (espressa automaticamente sotto la melodia):
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Coro a quattro voci in D maggiore (finale V-I):
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Banda in E minore: melodia cantata, chitarra TAB, batteria:
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Anacrusi, ripetizione, primo e secondo finale:
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Continuo barocco (funzioni su un basso scritto):
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

Espressione in 6/8 (B -bemolle maggiore; ciascuna misura = due quarti puntati):
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
~~~

## Suggerimenti

- Richiedi una cosa alla volta per brani più lunghi: prima la melodia, poi gli accordi, poi l'accompagnamento.
- Assegna un nome alla tonalità, all'indicazione del tempo e alla durata: *" 8 misura in 3/4, D maggiore"*.
- Incolla TonalScript esistente e dì cosa mantenere: *"Mantieni la melodia; aggiungi una linea di basso in <b> "*.
- Se l'editor segnala una riga, incolla nuovamente il messaggio all'assistente e chiedigli di correggere solo quella riga.
- Il prompt scrive i numeri (gradi della scala). Per leggere o modificare il risultato con i nomi delle note, cambia l'editor su cde ( `c d e f g a h`, con `h` per B ); la musica rimane la stessa.
- Il riferimento completo è [grammatica di TonalScript](../grammar/GRAMMAR.it.md).

---

Questa richiesta viene rilasciata sotto [MIT License](../LICENSE). Usarlo in un assistente non necessita di attribuzione; se pubblichi una copia o un adattamento, conserva l'avviso di copyright e il testo della licenza.
