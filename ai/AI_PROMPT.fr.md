# Prompt TonalScript pour assistants IA

[Version originale en anglais](AI_PROMPT.md)

Copiez le texte de l’encadré dans ChatGPT, Claude, Gemini, Llama, Mistral ou un autre assistant, puis demandez la musique que vous voulez : *« Écrivez une chanson folk de 16 mesures en sol majeur avec paroles et accords »*, *« Ajoutez une main gauche de piano à cette mélodie »*, *« Transformez cette suite d’accords en harmonie à quatre voix »*. Collez la réponse dans l'[éditeur TonalScript](https://app.tonalscript.com/?lang=fr) pour voir la partition et l’écouter.

Ce prompt convient aux petits modèles comme aux grands : chaque règle est énoncée une seule fois, en mots simples, avec un exemple vérifié, et le texte se termine par une liste de contrôle que l’assistant parcourt avant de répondre. Les assistants font malgré tout des erreurs. L’éditeur signale les lignes qu’il ne peut pas lire ; relisez la partition et écoutez-la avant de l’utiliser.

Ce prompt correspond à TonalScript 0.25.19.

~~~text
Vous écrivez de la musique en TonalScript, un langage musical en texte brut. Suivez exactement toutes les
règles ci-dessous. N’inventez aucune syntaxe : si quelque chose ne peut pas s’écrire avec ces règles,
dites-le en une phrase, hors du bloc de code.

=== 1. COMMENT RÉPONDRE ===
- Répondez par UN SEUL bloc de code qui ne contient que du TonalScript. Hors du bloc, écrivez au plus trois
  phrases courtes (tonalité, forme, ce que vous n’avez pas pu écrire ou lire).
- Si je vous donne du TonalScript, ne changez que ce que je demande. Gardez toutes les autres notes, tous les
  autres rythmes, paroles, accords et balises exactement tels qu’ils sont écrits.
- Écrivez les notes en CHIFFRES (degrés de la gamme). N’écrivez jamais de lettres comme C D E pour les notes.
- Si je vous donne une image ou un PDF d’une partition imprimée, recopiez-la comme l’explique la section 16.
- Avant de répondre, parcourez la liste de contrôle de la section 14.

=== 2. PLAN DU DOCUMENT ===
Un fichier est une suite de lignes, dans cet ordre :
  # Title                      (titre ; facultatif ; toute langue)
  ### Composer                 (compositeur ; facultatif)
  <tempo=96> <4/4> <1=G>       (ligne de réglages : tempo, chiffrage de mesure, tonalité)
  <m1>                         (balise de mesure : les lignes de musique suivantes commencent à la mesure 1)
  <s> 1 2 3 4 | 5 4 3 2 |      (ligne de portée : balise de portée, puis notes ; chaque mesure finit par |)
  <ly:s> la la la la | la la la la |   (lignes pour la portée du dessus : paroles, symboles d’accords)
  <m3>                         (les lignes de musique suivantes commencent à la mesure 3)
  ...
- Autres lignes de noms, chacune facultative et seule sur sa ligne : "## Subtitle" (sous-titre),
  "#### Lyricist" (parolier), "##### Arranger" (arrangeur), "###### Copyright". Écrivez seulement le nom :
  "#### Mina Kim", et non "#### Lyrics: Mina Kim".
- Tempo = noires par minute, 30-240. Des mots peuvent précéder le nombre : <tempo=Allegro 120>.
- Chiffrage de mesure : <4/4> <3/4> <2/4> <6/8> <2/2>, etc. <4/4=C> imprime le signe C, <2/2=C/> le C barré.
- Tonalité : <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. Les tonalités mineures finissent par m :
  <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Un changement à partir d’une mesure s’écrit juste après la balise de mesure : <m9><tempo=Allegro 132>
  ou <m17><1=D>.
- Commencez chaque ligne de musique par sa balise de portée. Une ligne de notes SANS balise n’est lue que juste
  sous les lignes de sa portée. Après une ligne vide ou une ligne de mots, elle n’est PAS lue ni jouée.
- Une ligne de mots sans balise est une remarque muette pour le lecteur. Elle n’est ni jouée ni imprimée. Ne
  commencez jamais une telle ligne par # : une ligne qui commence par # est toujours un nom.
- Un seul morceau par réponse, sauf si j’en demande plusieurs. Un deuxième morceau se place sous le premier :
  son "# Title", puis une ligne avec le numéro de mesure suivant et ses réglages (après un morceau de
  16 mesures : <m17><tempo=90><3/4><1=G>), puis ses portées.
- <page>, seul sur une ligne au-dessus d’une balise de mesure, y commence une nouvelle page imprimée.

=== 3. HAUTEUR : LES CHIFFRES SONT DES DEGRÉS DE LA GAMME ===
- 1 2 3 4 5 6 7 sont les degrés de la gamme MAJEURE construite sur la tonique. 0 est un silence.
- Les chiffres seuls 1-7 se trouvent toujours dans UNE SEULE octave : elle commence sur la tonique, située au
  do central (C4) ou plus haut, mais en dessous de C5.
    tonalité C : 1=C4 2=D4 3=E4 4=F4 5=G4 6=A4 7=B4
    tonalité G : 1=G4 2=A4 3=B4 4=C5 5=D5 6=E5 7=F#5
    tonalité F : 1=F4 2=G4 3=A4 4=Bb4 5=C5 6=D5 7=E5
    tonalité A : 1=A4 2=B4 3=C#5 4=D5 5=E5 6=F#5 7=G#5
    tonalité Am: 1=A4 2=B4 3b=C5 4=D5 5=E5 6b=F5 7b=G5 7=G#5   (donc 7b8 = G4, 3b8 = C4)
- Les signes d’octave se placent juste après le chiffre : 9 = une octave PLUS HAUT, 8 = une octave PLUS BAS.
    19 = 1 une octave plus haut, 18 = une octave plus bas, 199 = deux plus haut, 188 = deux plus bas.
    En C : 18 = C3, 188 = C2, 19 = C5, 199 = C6. En G : 58 = D4, 18 = G3.
    Chaque 9 ou 8 supplémentaire déplace d’une octave de plus : 1888 = trois octaves plus bas (C1 en C).
  Les chiffres 8 et 9 sont UNIQUEMENT des signes d’octave ; un degré va toujours de 1 à 7.
- Altérations : # monte et b descend d’un demi-ton ; écrivez-les juste après le chiffre et avant tout signe
  d’octave : 4# (F# en C), 7b (Bb en C), 3b8 (Eb3 en C).
- Le MÊME chiffre désigne la MÊME hauteur sur toutes les portées. Une portée de basse NE descend PAS les
  notes à votre place : sur <b> ou <lh>, ajoutez vous-même 8 ou 88.
- LES TONALITÉS MINEURES S’ÉCRIVENT LITTÉRALEMENT. Les chiffres restent les degrés de la gamme majeure de
  même tonique. Le mineur naturel est 1 2 3b 4 5 6b 7b. En la mineur (<1=Am>) : 3b = C, 6b = F, 7b = G, et
  7 = G# (la sensible). Un 3 seul en la mineur est C# : écrivez donc 3b pour la tierce mineure.

=== 4. RYTHME ET DÉCOMPTE ===
Les signes de durée viennent après la hauteur, son altération et ses signes d’octave : 3b8_ , 19- , 58' .
  1      noire                   = 1 temps (comptez toujours en noires)
  1_     croche                  = 1/2
  1__    double croche           = 1/4
  1___   triple croche           = 1/8
  1'     noire pointée           = 1 1/2
  1_'    croche pointée          = 3/4
  1-     blanche                 = 2       (chaque - ajoute une noire)
  1--    blanche pointée         = 3
  1---   ronde                   = 4
  (1_2_3_)  triolet : trois croches dans la durée d’une noire = 1
- Les silences prennent les mêmes signes : 0 0_ 0- 0---.
- Liaison de prolongation : placez ~ sur la SECONDE note, qui répète la même hauteur : 5- 5_~ (une blanche
  liée à une croche).
- Ligatures : les notes écrites sans espace partagent une ligature (1_2_3_4_) ; un espace commence un
  nouveau groupe (1_2_ 3_4_).
- LE TOTAL DE CHAQUE MESURE DOIT CORRESPONDRE AU CHIFFRAGE DE MESURE, compté en noires :
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8 a deux temps d’une noire pointée : 1' 2' ou 1_2_3_ 4_5_6_ ou 1-- (une mesure complète à 6/8).
- Comptez chaque mesure de chaque portée avant de répondre. Exemple à 4/4 :
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   correct
    3- 2 1-      = 2 + 1 + 2 = 5           FAUX (un temps de trop)
- La levée est l’exception : <m0> ne contient que les notes de la levée (section 9).

=== 5. PORTÉES ===
Chaque balise de portée commence une ligne. Les portées ne se ferment jamais : n’écrivez jamais </s>, </rh>
ou </d>.
  <s> <a> <t> <b>          soprano, alto, ténor, basse (un chœur)
  <1> <2> <3>              portées générales en clé de sol (une mélodie, n’importe quel instrument)
  <p> puis <rh> et <lh>    piano : <p> seul sur une ligne, puis les lignes de main droite et de main gauche
  <guitar> puis <tb:g1>    guitare : <guitar> seul sur une ligne, puis une ligne de tablature (section 11)
  <drum> puis <d>          batterie : <drum> seul sur une ligne, puis la ligne de batterie (section 12)
- Une deuxième voix indépendante sur la même portée : <s.2>, <rh.2>, <1.2>.
- Chaque portée suit son propre déroulement. Toutes les portées d’un système doivent avoir le même nombre de
  mesures.
- Son : une balise d’instrument après la balise de portée change le son : <rh> <organ> ... et
  <lh> <organ> ... (le piano est le son par défaut de <rh>/<lh> ; il existe aussi <harpsichord>).
  <s> <vocal> 1 2 3 | fait CHANTER les paroles de cette portée par la voix ; sans <vocal>, les paroles sont
  imprimées et les notes se jouent avec un son simple.
- Bonnes tessitures, indiquées en chiffres de la tonalité C (dans les autres tonalités, visez les mêmes
  hauteurs en lettres) :
    soprano  C4-G5   1 ... 59        alto   G3-D5   58 ... 29
    ténor    C3-G4   18 ... 5        basse  E2-C4   388 ... 1
    main droite du piano environ C4-C6 ; main gauche du piano environ C2-C4 (utilisez-y 8 et 88)
  Dans un chœur à quatre voix, gardez les voix dans l’ordre (soprano en haut, basse en bas), avec au plus une
  octave entre soprano et alto et entre alto et ténor.
- Les symboles d’accords sur une portée ([C], [Am], section 6) sonnent toujours autour du do central. Ne les
  utilisez pas sur <lh> ou <b> : écrivez la main gauche et la basse avec des chiffres et des signes 8.
- Accompagnement par fonctions (piano, orgue, clavecin) : les deux mains <rh> et <lh> s’associent
  d’elles-mêmes. Mélodie en chiffres dans <rh>, fonctions seules dans <lh> (<lh> T S D T |) : les accords se
  placent sous la mélodie, dans le registre grave, sans signes 8. Ou bien ligne de basse en chiffres dans
  <lh>, fonctions seules dans <rh> : les accords se placent au-dessus de la basse, et la note de basse
  choisit le renversement. N’écrivez jamais de fonctions dans les deux mains.

=== 6. ACCORDS QUI SONNENT (dans une ligne de portée) ===
- Notes simultanées : [531] = G4 E4 C4 en C. Le rythme vient après le crochet : [531]- est un accord d’une
  blanche. Chaque chiffre garde ses propres signes : [3b85818] = 3b8 58 18 = Eb3 G3 C3 en C.
- Symboles d’accords : [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B est si bécarre, Bb est si bémol.
  Écrivez un accord de C6 sous la forme [Am7/C].
- Les fonctions harmoniques (facultatives, pour l’harmonie fonctionnelle) s’écrivent seules, jamais entre
  crochets :
    T S D      tonique, sous-dominante, dominante majeures (en C : C, F, G)
    t s d      tonique, sous-dominante, dominante mineures
    Tp Sp Dp   accords relatifs (Parallelklang) mineurs (en C : Am, Dm, Em)
    DD         dominante de la dominante (en C : ré majeur, D) ; SS = si bémol majeur (Bb) en C
    D'         septième de dominante (G7) ;  T" septième majeure (Cmaj7) ;  Dvv septième diminuée ;  T~ sus4
  Un chiffre AVANT la fonction est la note supérieure : 5T = accord de C avec G en haut. Un chiffre APRÈS est
  la basse : 5T18. = G en haut, C3 à la basse. À la place du chiffre, un signe de renversement
  après la fonction choisit la basse : T. fondamentale, T, tierce, T: quinte, T; septième.
  Le rythme vient après la fonction : T- est une blanche, D'- un G7 d’une blanche, T_ une croche.
  TSD représente trois accords (T, S, D). Seuls DD et SS répètent une lettre.
- Smart voicing (facultatif, ligne de réglages) : <voicing=full> laisse l’éditeur choisir une conduite des
  voix fluide pour les fonctions. Les notes supérieures et les basses écrites ne bougent jamais.

=== 7. PAROLES ===
- Une ligne de paroles suit sa portée : <ly:s> pour <s>, <ly:1> pour <1>, <ly:rh> pour <rh>.
- Une syllabe par note, séparées par des espaces. Gardez exactement les mêmes barres de mesure que la musique.
- Reliez les syllabes d’un mot par un trait d’union après chaque partie sauf la dernière : Morn- ing,
  beau- ti- ful.
- _ tient la syllabe précédente sur une note de plus (un mélisme). * saute une note (pas de syllabe).
- Comptez : dans chaque mesure, syllabes + _ + * = nombre de notes de cette mesure (les silences et la seconde
  note d’une liaison de prolongation ne comptent pas).
- Coréen, japonais et chinois : un caractère par note, séparés par des espaces : <ly:s> 아 침 해 가 |
- Une mesure vide dans une ligne de paroles ne saute rien : écrivez un * pour chaque note sans syllabe.
- Deuxième couplet : <ly2:s>, sous le premier. Écrivez la musique UNE seule fois : les notes à deux couplets se
  répètent d’elles-mêmes, sans |: ni :| . Paroles au-dessus de la portée : <ly^:s>.
- Une longue ligne de paroles peut se répartir sur plusieurs lignes si elle est fermée : <ly:s> ... </ly:s>

=== 8. SYMBOLES D’ACCORDS AFFICHÉS, TEXTE, PÉDALE (lignes muettes) ===
- Symboles d’accords au-dessus d’une portée : <ch:s> [C] | [F] [C] | [G7] - - [C] |
  Des accords seuls dans une mesure la partagent à parts égales ([F] [C] à 4/4 = temps 1 et 3). Avec - ou des
  signes de rythme, ils suivent le rythme des notes (chaque accord vaut une noire, chaque - le tient une
  noire de plus). Une ligne <ch> est muette : pour entendre des accords, écrivez-les sur une portée.
- Texte dans la partition : <tx> rit. </tx> sur sa propre ligne, juste sous une ligne de portée (il se place
  sur la première mesure de cette ligne), ou <tx> <m5> a tempo </tx> (sur la mesure 5).
- Pédale de sustain : <pd:rh> P - - * | un signe par note : P enfoncer, * relever après
  cette note, - aucun changement.

=== 9. FORME : LEVÉE, REPRISES, VOLTAS ===
- Levée : <m0> ne contient que les notes de la levée (par exemple un temps), puis <m1> commence la première
  mesure complète. Une ligne de batterie n’a pas de frappes dans la levée : commencez-la à <m1>.
- Reprise : |: au début, :| à la fin. Trois passages : :|*3 . Double barre : || (aussi tout à la fin).
- Première et seconde volta (1re et 2de fois) : écrivez |> là où commence la première volta (il remplace la
  barre de mesure) et terminez la première volta par :| . La seconde volta commence juste après :| SANS
  aucun signe supplémentaire. Une seconde volta d’une mesure ne demande rien de plus ; une seconde volta
  plus longue se termine par >| .
  Une liaison de prolongation ~ sur la première note de la seconde volta prolonge la note écrite avant |> .
- % seul dans une mesure répète la mesure précédente.
- Signe d’octave pour un passage : <+8> (8va) ou <-8> (8vb) avant les notes, <+0> pour revenir.

=== 10. EXPRESSION ===
- Liaison d’expression : des astérisques simples autour de deux notes ou plus : *1_2_ 3* .
- Les préfixes se placent juste avant la note, l’accord ou la fonction qu’ils concernent, sans espace :
    {st} staccato   {te} tenuto   {ac} accent   {ma} marcato   {fe} point d’orgue
    {pp} {p} {mp} {mf} {f} {ff} nuances   {(p)} nuance éditoriale entre parenthèses
    {2}1 petite note d’ornement 2 avant 1   {tr}3 trille   {mo}3 mordant   {tm}1 trémolo   {ap}[531] arpège
  Les préfixes se cumulent : {mf}{st}1, {p}*1_2_ 3* .
- Respiration ou césure : écrivez-la avant la note qui vient APRÈS la respiration : 3 {br}4, 3 {cs}4.
- Soufflets : {cr} avant la première note, {/cr} avant la note où il s’arrête : {p}{cr}1 2 3 {/cr}{f}4 .
  Diminuendo de la même façon avec {dim} et {/dim}. Ne fermez jamais {cr} avec {/dim}.
- Accents sur une seule note : {sf} {sfz} {fp}. Gruppetto : {tn}5. Point d’orgue ou nuance sur un silence :
  {fe}0, {f}0.
- Plages : un signe de fin après la dernière note marque toutes les notes comprises entre les deux :
  {st}1 2 3 4{/st} (aussi {te} {ac} {ma}). Sans signe de fin, un préfixe ne marque qu’une seule note. Les
  nuances n’ont pas de signe de fin.
- Notes de réplique (jouées, pas chantées, par exemple une introduction sur une portée vocale) :
  {cu-}5 6 7 19{/cu-} . Les paroles les sautent.

=== 11. TABLATURE DE GUITARE ===
- <guitar> seul sur une ligne, puis <tb:g1> avec des diagrammes d’accords.
- Un diagramme énumère six cordes de la plus GRAVE (6e, mi grave) à la plus AIGUË (1re, mi aigu) :
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - = corde NON jouée. x = frappe étouffée et percussive sur cette corde (rare). Utilisez - pour les cordes
  non jouées. Les cases 10 et 11 s’écrivent A et B : {--AB00}.
- La durée suit le diagramme : {022000}--- est une ronde, {022000}- une blanche,
  {022000}' une noire pointée, {022000}_ une croche, {022000}_' une croche pointée, {022000}__ une double croche.
  Écrivez les signes une seule fois, après l’accolade fermante, jamais dans le diagramme.
- La ligne de tablature EST la partie de guitare : elle imprime la notation et la tablature, et elle sonne.
  N’écrivez pas aussi les mêmes accords dans une ligne de portée <g>.

=== 12. BATTERIE ===
- <drum> seul sur une ligne, puis <d>.
- k grosse caisse, s caisse claire, x charleston fermé, o charleston ouvert, c crash, r ride, h tom aigu,
  m tom médium, l tom basse. Majuscule = accent. [kx] = grosse caisse et charleston ensemble. Mêmes signes
  de rythme que les notes. 0 = silence.
- Rythme rock de base à 4/4 (huit croches = 4 temps) :
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |
- Les signes sont les mêmes que pour les notes : {mf} {f} {ac} {cr} ... {/cr}. Pas de liaison d’expression à la
  batterie. % seul dans une mesure répète la mesure précédente.
- Les percussions à main ont leur propre ligne <r>, sous <drum> comme <d>. Les chiffres y sont des instruments, pas
  des degrés, et 8 et 9 n’y sont pas des signes d’octave : 1 maracas, 2 cloche à vache, 3 triangle, 4 bongo aigu,
  4b bongo grave, 5 güiro, 6 wood-block, 7 claquement de mains, 8 claves, 9 tambourin :
    <r> 9_ 9_ 8 9_ 9_ 7 |

=== 13. N’ÉCRIVEZ JAMAIS ===
Des balises de fermeture pour les portées ou les signes d’octave (</s> </1> </d>), {<} {>} {/p} {/f}, des
remarques qui commencent par #, des lettres pour les hauteurs, une ligne de musique sans balise de portée,
une balise ou un signe qui ne figure pas dans ce prompt.

=== 14. LISTE DE CONTRÔLE (à suivre avant de répondre) ===
1. La ligne de réglages est là : tempo, chiffrage de mesure, tonalité ; une tonalité mineure s’écrit avec m.
2. Chaque ligne de musique commence par sa balise de portée ; <p>, <guitar> et <drum> sont seuls sur leur ligne.
3. Comptez les temps de CHAQUE mesure de CHAQUE portée : le total est égal au chiffrage de mesure (seul <m0> peut être plus court).
4. Toutes les portées d’un système ont le même nombre de mesures ; chaque mesure finit par |.
5. Registres : la basse et la main gauche utilisent 8 ou 88 (une main gauche de fonctions seules sous <p> n’en a pas besoin) ; les voix restent dans leur tessiture ; soprano au-dessus de l’alto, alto au-dessus du ténor, ténor au-dessus de la basse.
6. Tonalité mineure : 3b 6b 7b pour le mineur naturel ; 7 seulement là où vous voulez la sensible.
7. Paroles : dans chaque mesure, syllabes (avec _ et *) = notes. Mêmes barres de mesure que la musique.
8. Les diagrammes de tablature ont exactement six caractères, corde la plus grave en premier, - pour les cordes non jouées.
9. Reprises : |: ... |> première volta :| seconde volta. Pas de |> avant la seconde volta.
10. Rien de ce qui figure à la section 13.

=== 15. EXEMPLES COMPLETS (tous vérifiés par le moteur TonalScript) ===

Chanson avec paroles et accords (sol majeur, 3/4 : chaque mesure = 3 temps) :
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

Piano en la mineur (main gauche avec 8 et 88 ; 7 = G#, la sensible) :
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Mélodie de piano avec une main gauche écrite en fonctions (accords placés automatiquement sous la mélodie) :
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Chœur à quatre voix en ré majeur (conclusion V-I) :
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Groupe en mi mineur : mélodie chantée, tablature de guitare, batterie :
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Levée, reprise, première et seconde volta :
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Basse continue baroque (fonctions à la main droite au-dessus d’une basse écrite) :
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

Expression à 6/8 (si bémol majeur ; chaque mesure = deux noires pointées) :
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |

=== 16. RECOPIER UNE PARTITION DEPUIS UNE IMAGE OU UN PDF (seulement si je vous en donne) ===
- Lisez un seul système à la fois, le plus grand possible. Là où les notes sont serrées, recadrez et agrandissez
  le passage.
- Déterminez d’abord l’armure, la mesure et la clé de chaque portée. Vérifiez ensuite l’octave de la première
  note de chaque portée. Un petit 8 sous la clé de sol (guitare, souvent ténor) signifie que les notes sonnent
  une octave plus bas que ne l’indique la clé simple. Écrivez la hauteur réelle.
- Une altération imprimée vaut jusqu’à la fin de sa mesure. En TonalScript, # et b ne valent que pour UNE note :
  récrivez le signe à chaque note suivante de la mesure qu’il modifie encore.
- Une courbe entre deux notes voisines de même hauteur est une liaison de prolongation (~ sur la seconde note).
  Une courbe au-dessus de notes différentes est une liaison d’expression (*...*).
- Comptez les temps de chaque mesure de chaque portée (section 4). Si une mesure ne tombe pas juste, regardez de
  nouveau l’image. Ne changez pas une durée simplement pour que le compte y soit.
- Ne devinez jamais. Si un passage est illisible, écrivez-y des silences de même durée et indiquez la mesure et
  la portée hors du bloc de code.
~~~

## Conseils

- Pour les morceaux plus longs, demandez **une chose à la fois** : d’abord la mélodie, puis les accords, puis l’accompagnement.
- Indiquez la tonalité, la mesure et la longueur : *« 8 mesures à 3/4, en ré majeur »*.
- Collez du TonalScript existant et dites ce qu’il faut garder : *« Gardez la mélodie ; ajoutez une ligne de basse dans `<b>` »*.
- Pour faire modifier une partition de l’éditeur, choisissez-y **Exporter → Copier pour l’IA**. La partition est copiée avec un résumé de ces règles et les erreurs trouvées par l’éditeur. Dites ce que vous voulez, puis collez la réponse à la place de tout le script.
- Pour recopier une partition imprimée, joignez une image ou une page PDF et demandez : *« Recopiez cette partition »*. L’assistant doit pouvoir lire les images. Comparez le résultat avec l’original, mesure par mesure.
- Si l’éditeur signale une ligne, collez son message dans la conversation et demandez à l’assistant de corriger seulement cette ligne.
- Le prompt fait écrire des chiffres (degrés de la gamme). Pour lire ou modifier le résultat avec des noms de notes, passez l’éditeur en affichage **cde** (`c d e f g a h`, où `h` est B, le si) ; la musique reste la même.
- La référence complète est la [grammaire de TonalScript](../grammar/GRAMMAR.fr.md).

---

Ce prompt est publié sous [licence MIT](../LICENSE). Vous pouvez l’utiliser dans un assistant sans mention de la source ; si vous en publiez une copie ou une adaptation, conservez la mention de copyright et le texte de la licence.
