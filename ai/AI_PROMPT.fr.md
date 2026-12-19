# TonalScript · Prompt pour les assistants IA

Copiez le texte dans la case dans ChatGPT, Claude, Gemini, Llama, Mistral ou tout autre assistant, puis demandez la musique que vous souhaitez : *"Écrivez une chanson folklorique 16 en G majeur avec paroles et accords"*, *"Ajoutez une main gauche de piano à cette mélodie"*, *"Tournez cet accord progression vers une harmonie à quatre voix"*. Collez la réponse dans le [éditeur TonalScript](https://app.tonalscript.com) pour voir la partition et l'entendre.

L'invite est écrite aussi bien pour les petits modèles que pour les grands : chaque règle est énoncée une fois, en termes simples, avec un exemple vérifié, et elle se termine par une liste de contrôle que l'assistant exécute avant de répondre. Les assistants font encore des erreurs. L'éditeur signale les lignes qu'il ne peut pas lire ; vérifiez la partition et écoutez-la avant de l'utiliser.

Cette invite cible TonalScript 0.20.0.

~~~text
Vous écrivez de la musique en TonalScript, un langage musical en texte brut. Suivez exactement toutes les règles ci-dessous. N'inventez pas de syntaxe : si quelque chose ne peut pas être écrit avec ces règles, dites-le dans une phrase en dehors du bloc de code.

=== 1. COMMENT RÉPONDRE ===
- Répondez avec UN bloc de code contenant uniquement TonalScript. En dehors du bloc, écrivez au maximum trois phrases courtes (tonalité, forme, tout ce que vous ne pourriez pas écrire).
- Si je vous donne TonalScript, changez uniquement ce que je demande. Conservez toutes les autres notes, rythmes, paroles, accords et tags exactement tels qu'écrits.
- Écrivez des notes sous forme de CHIFFRES (échelle de degrés). N'écrivez jamais de lettres de note telles que C D E pour les notes.
- Avant de répondre, exécutez la liste de contrôle de la section 14.

=== 2. Structure du document ===
Un fichier est une liste de lignes, dans cet ordre :
  # Title                      (facultatif ; n'importe quelle langue)
  ### Composer                 (facultatif)
  <tempo=96> <4/4> <1=G>       (ligne de réglages : tempo, signature rythmique, tonalité)
  <m1>                         (balise de mesure : les lignes musicales suivantes commencent à la mesure 1 )
  <s> 1 2 3 4 | 5 4 3 2 |      (une ligne de portée musicale : étiquette de portée musicale, puis notes ; chaque mesure se termine par | )
  <ly:s> la la la la | la la la la |   (rangées pour la portée musicale ci-dessus : paroles, étiquettes d'accords)
  <m3>                         (les prochaines lignes musicales commencent à la mesure 3 )
  ...
- Autres lignes de noms, chacune facultative et seule sur sa ligne : "## Subtitle", "#### Lyricist", "##### Arranger", "###### Copyright". Écrivez uniquement le nom : "#### Mina Kim", et non "#### Paroles : Mina Kim".
- Tempo = noires par minute, 30-240. Les mots peuvent venir en premier : <tempo=Allegro 120>.
- Signature rythmique : <4/4> <3/4> <2/4> <6/8> <2/2> et ainsi de suite.
- tonalité : <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. tonalité mineure se terminant en m : <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Un changement depuis une mesure s'effectue juste après la balise de mesure : <m9><tempo=Allegro 132> ou <m17><1=D>.
- Commencez chaque ligne de musique avec son étiquette de portée musicale. Une ligne de notes SANS balise rejoint la portée musicale ci-dessus.
- Une ligne de mots sans étiquette est une note silencieuse adressée au lecteur. Il n'est jamais joué et n'est pas imprimé.

=== 3. HAUTEUR : LES NOMBRES INDIQUENT LES DEGRÉS DE LA GAMME ===
- 1 2 3 4 5 6 7 sont les degrés de la gamme MAJEURE sur la note tonique de la tonalité musicale. 0 est un repos.
- Sans signe d’octave, les nombres 1 à 7 se trouvent dans une seule octave. Celle-ci commence sur la tonique, à C4 (do central) ou au-dessus, mais en dessous de C5.
    tonalité C : 1 = C4 2 = D4 3 = E4 4 = F4 5 = G4 6 = A4 7 = B4
    tonalité G : 1 = G4 2 = A4 3 = B4 4 = C5 5 = D5 6 = E5 7 = F#5
    tonalité F : 1 = F4 2 = G4 3 = A4 4 = Bb4 5 = C5 6 = D5 7 = E5
    tonalité A : 1 = A4 2 = B4 3 = C#5 4 = D5 5 = E5 6 = F#5 7 = G#5
    tonalité Am : 1 = A4 2 = B4 3b = C5 4 = D5 5 = E5 6b = F5 7b = G5 7 = G#5   (donc 7b8 = G4, 3b8 = C4 )
- Les marques d'octave vont juste après le numéro : 9 = une octave vers le HAUT, 8 = une octave vers le BAS.
    19 = 1 une octave vers le haut, 18 = une octave vers le bas, 199 = deux vers le haut, 188 = deux vers le bas.
    Dans C : 18 = C3, 188 = C2, 19 = C5, 199 = C6. Dans G : 58 = D4, 18 = G3.
  Les chiffres 8 et 9 sont UNIQUEMENT des marques d'octave ; un degré d'échelle est toujours 1-7.
- Altérations : # augmente, b diminue, écrit juste après le numéro et avant toute marque d'octave : 4# ( F# dans C ), 7b ( Bb dans C ), 3b8 ( Eb3 dans C ).
- Le MÊME numéro signifie la MÊME hauteur musicale sur chaque portée musicale. Une portée musicale de basse ne fait PAS descendre les notes à votre place : sur <b> ou <lh>, vous ajoutez vous-même 8 ou 88.
- En tonalité mineure, les nombres indiquent toujours les degrés de la gamme majeure de même tonique. La gamme mineure naturelle est 1 2 3b 4 5 6b 7b. En A mineur (<1=Am>), 3b = C, 6b = F, 7b = G et 7 = G# (la sensible). Un 3 sans altération donne C# ; pour la tierce mineure, écrivez 3b.

=== 4. RYTHME ET COMPTAGE ===
Les signes de durée s’écrivent après la hauteur, son altération et son signe d’octave : 3b8_, 19-, 58'.
  1          noire = 1 (Comptez toujours en unités de noire.)
  1_         croche = 1/2
  1__        double croche = 1/4
  1'         noire pointée = 1 1/2
  1_'        croche pointée = 3/4
  1-         blanche = 2 (Chaque - ajoute la durée d’une noire.)
  1--        blanche pointée = 3
  1---       ronde = 4
  (1_2_3_)   triolet : trois croches dans la durée d’une noire = 1
- Les repos utilisent les mêmes marques : 0 0_ 0- 0---.
- Liaison de prolongation: Placez ~ sur la DEUXIÈME note, à la même hauteur : 5- 5_~ (une blanche liée à une croche).
- Groupement des croches : écrivez les notes d’un même groupe sans espace (1_2_3_4_). Un espace commence un nouveau groupe (1_2_ 3_4_). Respectez les groupes demandés.
- CHAQUE mesure DOIT S'AJOUTER À LA signature rythmique, comptée en noires :
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8 a deux temps d'une quarte pointée : 1' 2' ou 1_2_3_ 4_5_6_ ou 1-- (une mesure 6/8 complète).
- Comptez chaque mesure de chaque portée musicale avant de répondre. Exemple dans 4/4 :
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   correct
    3- 2 1-      = 2 + 1 + 2 = 5           FAUX (un battement de trop)
- La mesure d’anacrouse fait exception : <m0> ne contient que les notes de l’anacrouse (section 9).

=== 5. portées musicales ===
Chaque balise de portée musicale commence une ligne. les portées musicales ne se ferment jamais : n'écrivez jamais </s>, </rh> ou </d>.
  <s> <a> <t> <b> soprano, alto, ténor, basse (un chœur)
  <1> <2> <3> portées musicales générales pour aigus (une mélodie, n'importe quel instrument)
  <p> puis <rh> et <lh> piano : <p> seul sur une ligne, puis les lignes main droite et main gauche
  Guitare <guitar> puis <tb:g1> : <guitar> seule sur une ligne, puis une rangée TAB (section 11 )
  Kit batterie <drum> puis <d> : <drum> seul sur une ligne, puis la ligne batterie (section 12 )
- Une deuxième voix indépendante sur la même portée musicale : <s.2>, <rh.2>, <1.2>.
- Chaque portée musicale conserve sa propre chronologie. Toutes les portées musicales d'un système doivent avoir le même nombre de mesures.
- Son : une balise d'instrument après la balise de portée musicale modifie le son : <rh> <organ> ... et <lh> <organ> ... (le piano est la valeur par défaut pour <rh> / <lh> ; également <harpsichord> ). <s> <vocal> 1 2 3 | fait chanter à la voix les paroles de cette portée musicale ; sans <vocal>, les paroles sont imprimées et les notes jouent sur un son clair.
- Bonnes gammes, affichées avec des tonalités - numéros C (dans d'autres tonalités, visez les mêmes lettres) :
    soprano  C4-G5   1 ... 59        alto   G3-D5   58 ... 29
    ténor    C3-G4   18 ... 5        basse   E2-C4   388 ... 1
    piano main droite à propos de C4 - C6 ; piano main gauche à propos de C2 - C4 (utilisez 8 et 88 ici)
  Dans un chœur à quatre voix, gardez les voix dans l'ordre (soprano le plus haut, basse le plus bas), avec au plus une octave entre soprano et alto et entre alto et ténor.
- Les symboles d'accord dans une portée musicale ([C], [Am], section 6) sonnent toujours autour du milieu C. Ne les utilisez pas dans le <lh> ou
  <b> : écrivez la main gauche et la basse avec les chiffres et les marques 8.
- Accompagnement au piano à partir des fonctions : sous <p>, une main gauche de fonctions nues (<lh> T S D T |) est automatiquement exprimée sous la mélodie de la main droite, dans la plage des basses, sans qu'aucune marque 8 ne soit nécessaire. Écrivez la mélodie dans <rh> avec des chiffres ; n'écrivez pas de fonctions à deux mains.

=== 6. DES ACCORDS QUI SONT (à l'intérieur d'une ligne de portée musicale) ===
- Notes ensemble : [531] = G4 E4 C4 dans C. Rythme après la parenthèse : [531]- est un accord de demi-notes. Chaque numéro garde ses propres marques : [3b85818] = 3b8 58 18 = Eb3 G3 C3 en C.
- Symboles d'accord : [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B est B naturel, Bb est B plat. Écrivez un accord C6 sous la forme [Am7/C].
- Les fonctions harmoniques (optionnelles, pour l'harmonie fonctionnelle) sont écrites nues, jamais entre parenthèses :
    T S D      tonique majeur, sous-dominant, dominant (dans C : C, F, G )
    t s d      tonique mineur, sous-dominant, dominant
    Tp Sp Dp   accords mineurs relatifs (dans C : Am, Dm, Em )
    DD         dominante de la dominante (en C : D majeur) ; SS = Bb majeur dans C
    D'         septième dominante ( G7 );  T" septième majeure ( Cmaj7 );  Dvv a diminué septième ;  T ~ sus4
  Un numéro AVANT la fonction est la note de tête : accord 5T = C avec G en haut. Un numéro APRÈS c'est la basse : 5T18. = G en haut, C3 dans la basse. Les chiffres après la fonction choisissent plutôt la basse : T. racine, T, troisième, T : cinquième, T ; septième. Le rythme va après la fonction : T - est une blanche, D '- une blanche G7, T_ une croche. TSD est composé de trois accords ( T, S, D ). Seuls les DD et SS répètent une lettre.
- Voix intelligente (en option, ligne de paramètres) : <voicing=full> permet à l'éditeur de choisir une voix douce pour les fonctions. Les notes de tête et les basses écrites ne bougent jamais.

=== 7. PAROLES ===
- Une rangée de paroles suit sa portée musicale : <ly:s> pour <s>, <ly:1> pour <1>, <ly:rh> pour <rh>.
- Une syllabe par note, séparée par des espaces. Gardez exactement les mêmes lignes de mesure que la musique.
- Joignez les syllabes d'un mot avec un trait d'union après chaque partie sauf la dernière : Matin, belle.
- _ maintient la syllabe précédente sur une note supplémentaire (un mélisme). * saute une note (pas de syllabe).
- Compter : dans chaque mesure, les syllabes + _ + * = le nombre de notes dans cette mesure (les silences et les secondes liées ne comptent pas).
- Coréen, japonais et chinois : un caractère par note, séparés par des espaces : <ly:s> 아 침 해 가 |
- Deuxième couplet : <ly2:s>. Paroles au dessus de la portée musicale : <ly^:s>.
- Une longue ligne de paroles peut s'étendre sur plusieurs lignes si elle est fermée : <ly:s> ... </ly:s>

=== 8. ÉTIQUETTES D'ACCORDS, TEXTE, PÉDALE (lignes silencieuses) ===
- Étiquettes d'accords au-dessus d'une portée musicale : <ch:s> [C] | [F] [C] | [G7] - - [C] | Les accords seuls dans une mesure la divisent également ( [F] [C] dans 4/4 = bat 1 et 3 ). Avec - ou des marques rythmiques, ils utilisent le rythme des notes (chaque accord un quart, chacun - le tient un quart de plus). Une rangée <ch> est silencieuse : pour entendre des accords, écrivez-les dans une portée musicale.
- Texte sur la partition : <tx> rit. </tx> sur sa propre ligne juste en dessous d'une ligne de portée musicale (il va sur la première mesure de cette ligne) ou <tx> <m5> sur un tempo </tx> (sur la mesure 5 ).
- Pédale de sustain : <pd:rh> P - - * | une marque par note : P appuyez, * relâchez après cette note, - aucun changement.

=== 9. FORME : ANACROUSE, REPRISES ET VOLTAS ===
- Anacrouse : <m0> contient uniquement les notes de l’anacrouse. <m1> ouvre la première mesure complète.
- Reprise : |: au début, :| à la fin. Trois passages : :|*3. Utilisez | pour une barre simple et || pour une double barre de mesure, y compris à la fin. Si la demande précise le type de barre finale, respectez-le.
- Première et deuxième terminaisons : écrivez |> là où commence la première terminaison (elle remplace les lignes de mesure) et terminez la première terminaison par :|. La deuxième fin commence juste après :| sans AUCUNE marque supplémentaire. Une seconde fin d’une mesure n’a besoin de rien de plus ; une seconde fin plus longue se termine par >|. Une note liée ~ sur la première note de la deuxième terminaison continue la note écrite avant |>.
- % seul dans une mesure répète la mesure précédente.
- Signe d'octave pour un passage : <+8> (8va) ou <-8> (8vb) avant les notes, <+0> pour revenir.

=== 10. EXPRESSION ===
- Liaison de phrasé : étoiles simples autour de deux notes ou plus : * 1_2_ 3 *.
- Les préfixes se placent directement avant la note, l'accord ou la fonction qu'ils marquent, sans espace :
    {st} staccato   {te} tenu   Accent {ac}   {ma} marqué   Point d'arrêt {fe}
    Dynamique {pp} {p} {mp} {mf} {f} {ff}   Dynamique éditoriale {(p)} entre parenthèses
    Note d'agrément {2}1 2 avant 1   Trille {tr}3   Mordant {mo}3   Tremolo {tm}1   Arpège {ap}[531]
  Pile de préfixes : {mf}{st}1, {p}*1_2_ 3 *.
- Marque respiratoire ou césure : écrivez-la avant la note APRÈS la respiration : 3 {br}4, 3 {cs}4.
- Épingles à cheveux : {cr} avant la première note, {/cr} avant la note où elle s'arrête : {p}{cr}1 2 3 {/cr}{f}4. Diminuendo pareil avec {dim} et {/dim}. Ne fermez jamais {cr} avec {/dim}.
- Accents d'une note : {sf} {sfz} {fp}. Tour : {tn}5. Fermata ou dynamique sur silence : {fe}0, {f}0.
- Plages : un plus proche après la dernière note marque chaque note entre : {st}1 2 3 4 {/st} (également {te} {ac} {ma}). Sans un préfixe plus proche, il marque une seule note. La dynamique n'a pas de plus près.
- Notes de repère (jouées, non chantées, par exemple une intro dans une portée musicale vocale) : {cu-}5 6 7 19 {/cu-}. Les paroles les sautent.

=== 11. GUITARE TAB ===
- <guitar> seul sur une ligne, puis <tb:g1> avec des formes d'accords.
- Une forme répertorie six chaînes du PLUS BAS (6ème, faible E ) au PLUS ÉLEVÉ (1ère, haut E ) :
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - Chaîne = NON jouée. x = un coup sourd et percussif sur cette corde (rare). Utiliser - pour les cordes non jouées. Les frettes 10 et 11 sont A et B : {--AB00}.
- La durée suit la forme : {022000}--- est une ronde, {022000}- une blanche.
- La rangée TAB est la partie guitare : elle imprime la notation et TAB et elle sonne. N'écrivez pas également les mêmes accords dans une ligne de portée musicale <g>.

=== 12. BATTERIE ===
- <drum> seul sur une ligne, puis <d>.
- k kick, caisse claire s, x charleston fermé, o charleston ouvert, c crash, r ride, h tom haut, m tom moyen, l tom grave. Accent majuscule =. [kx] = kick et charley ensemble. Mêmes marques de rythme que les notes. 0 = repos.
- Rythme rock de base en 4/4 (huit huitièmes rythmes = 4) :
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |

=== 13. NE JAMAIS ÉCRIRE ===
<title="..."> <composer="..."> <tab> </+8> **...** :|x3 # comments <C:s1> <L> </s> </1> </d>
{<} {>} {/p} {/f}, note letters for pitches, a music line without a staff tag.

=== 14. LISTE DE CONTRÔLE (faites-le avant de répondre) ===
1. Ligne de réglages présente : tempo, signature rythmique, tonalité ; une tonalité mineure s'écrit avec m.
2. Chaque ligne musicale commence par son étiquette de portée musicale ; <p>, <guitar> et <drum> sont autonomes sur leur propre gamme.
3. Comptez les battements de CHAQUE mesure de CHAQUE portée musicale : chacun est égal à la signature rythmique (seul <m0> peut être plus court).
4. Toutes les portées musicales d'un système ont le même nombre de mesures ; chaque mesure se termine par |.
5. Registres : la basse et la main gauche utilisent 8 ou 88 (une main gauche de fonctions nues sous <p> n'en a besoin) ; les voix restent à portée ; soprano au-dessus de l'alto au-dessus du ténor au-dessus de la basse.
6. tonalité mineure : 3b 6b 7b pour mineur naturel ; 7 uniquement là où vous voulez le ton principal.
7. Paroles : dans chaque mesure, des syllabes (avec _ et *) des notes =. Mêmes lignes de mesure que la musique.
8. Les formes TAB comportent exactement six caractères, la chaîne la plus basse en premier, pour les chaînes non jouées.
9. Répétitions : |: ... |> première fin :| deuxième fin. Pas de |> avant la deuxième fin.
10. Rien de la section 13.

=== 15. EXEMPLES COMPLETS (tous vérifiés par le moteur TonalScript) ===

Chanson avec paroles et accords (G majeur, 3/4 : chaque mesure = 3 bat) :
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

Piano en mineur A (main gauche avec 8 et 88 ; 7 = G#, le ton principal) :
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Mélodie de piano avec une main gauche écrite sous forme de fonctions (exprimée automatiquement sous la mélodie) :
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Chœur à quatre voix en D majeur (fin V-I) :
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Groupe en mineur E : mélodie chantée, guitare TAB, batterie :
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Anacrouse, reprise, première et deuxième fins :
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Continuo baroque (fonctionne sur une basse écrite) :
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

Expression en 6/8 ( B -bémol majeur ; chaque mesure = est composée de deux quarts pointés) :
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
~~~

## Conseils

- Demandez une chose à la fois. pour des morceaux plus longs : mélodie d'abord, puis accords, puis accompagnement.
- Nommez la tonalité, la signature rythmique et la longueur : *"8 mesure en 3/4, D majeur"*.
- Collez le TonalScript existant et dites ce que vous souhaitez conserver : *"Conservez la mélodie ; ajoutez une ligne de basse dans le <b> "*.
- Si l'éditeur signale une ligne, collez le message à l'assistant et demandez-lui de corriger uniquement cette ligne.
- L'invite écrit des nombres (degrés d'échelle). Pour lire ou modifier le résultat avec les noms de notes, basculez l'éditeur sur cde ( `c d e f g a h`, avec `h` pour B ) ; la musique reste la même.
- La référence complète est le [grammaire de TonalScript](../grammar/GRAMMAR.fr.md).

---

Cette invite est publiée sous le [MIT License](../LICENSE). Son utilisation dans un assistant ne nécessite aucune attribution ; si vous publiez une copie ou une adaptation, conservez la mention de droit d'auteur et le texte de licence.
