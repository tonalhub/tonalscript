# Grammaire de TonalScript

TonalScript écrit la musique sous forme de texte brut : mélodie, rythme, harmonie, paroles, tableaux d'accords, guitare TAB et batterie. Un fichier TonalScript est lisible dans n'importe quel éditeur de texte, peut être écrit à la main ou par un assistant AI et s'ouvre dans le [éditeur TonalScript](https://app.tonalscript.com) sous forme de notation et de son.

Ce guide décrit la **grammaire 1.0** de TonalScript 0.20 (décembre 2026). Tous les exemples complets en blocs `tonalscript` ont été vérifiés avec le moteur TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Sommaire: [Document](#1-document) · [Hauteur des notes](#2-pitch) · [Rythme](#3-rhythm) · [Accords et harmonie](#4-chords-and-harmony) · [Portées et couches](#5-staves-and-layers) · [Paroles, symboles d’accords et texte de partition](#6-lyrics-chord-charts-and-score-text) · [Forme et reprises](#7-form-and-repeats) · [Signes d’octave](#8-octave-signs) · [Articulation et expression](#9-articulation-and-expression) · [Batterie et percussions](#10-drums-and-percussion) · [Tablature de guitare](#11-guitar-tab) · [Options du document](#12-document-options) · [Notation saisie et notation affichée](#13-typed-and-displayed-forms) · [Anciennes écritures](#14-retired-spellings) · [Écrire un script correct](#15-writing-a-correct-script)

<a id="1-document"></a>

## 1. Document

Un document est une séquence de lignes. Les tags sont écrits entre crochets : `<tempo=84>`, `<s>`, `<ly>`.

| Ligne | Signification |
| --- | --- |
| `# Title` | Titre. `## Subtitle`, `### Composer`, `#### Lyricist`, `##### Arranger` et `###### Copyright` fonctionnent de la même manière : écrire le nom seul, un niveau par ligne. La première ligne de chaque niveau compte. |
| `<tempo=84> <4/4> <1=C>` | Paramètres : tempo des noires, signature rythmique et tonalité. |
| `<m1>` | Commence à mesurer 1 et un nouveau système de portées musicales. `<m2>`, `<m3>`… démarrez les mesures plus tard. |
| `<s> 1 2 3 5 \|` | Une ligne musicale : une étiquette de portée musicale, puis des notes. |
| toute autre ligne de mots | Texte brut. Il n'est jamais joué et n'apparaît pas dans la partition. |

Une ligne de notes sans balise continue la portée musicale écrite au-dessus d'elle (portée musicale 1 s'il n'y en a pas), même après une ligne vierge. Commencez chaque ligne musicale avec sa balise de portée musicale et conservez les notes en dehors des paragraphes de prose.

### Paramètres

- Tempo `<tempo=84>` : noires par minute, 30–240. Les mots de tempo peuvent se placer avant le numéro ou seuls : `<tempo=Allegro 120>` imprime *Allegro* en gras avec ♩ = 120, et `<tempo=Andante mosso>` imprime les mots et maintient le tempo déjà en cours ( 60 lorsqu'il ouvre la pièce). Les mots commencent par une lettre ; un numéro final est toujours le tempo, alors écrivez "Tempo I", pas "Tempo 1".
- Signature temporelle  `<3/4>`, `<6/8>` : numérateur 1–16, dénominateur 2, 4, 8 ou 16.
- Tonalité  `<1=C>`, `<1=F#>`, `<1=Bb>` ; tonalité mineure se terminant par `m` : `<1=Am>`, `<1=C#m>`.

Un réglage placé après une balise de mesure change à partir de cette mesure, pour toutes les portées musicales : `<m5><tempo=90><3/4><1=G>`. Après une ligne vide et avec une rangée de portée musicale juste en dessous, une telle ligne commence également le passage à cette mesure, comme une ligne nue `<m5>` : une voix ou une rangée de paroles écrites pour la première fois ici, comme `<s.2>`, commence à la mesure 5. Entre les rangées d'un passage, cela ne fait que changer le décor.

### Anacrouse

`<m0>` est une mesure d'anacrosie avec sa longueur réelle. `<m1>` le suit.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

<a id="2-pitch"></a>

## 2. Hauteur des notes

### Degrés de la tonalité

`1` – `7` sont les degrés de la gamme majeure sur la note tonique de la tonalité musicale, `0` est un silence. Dans C, `1` est C4 (C du milieu).

| Écrire | Signification |
| --- | --- |
| `1 2 3 4 5 6 7` | Dans C : C D E F G A B |
| `19` / `18` | Une octave vers le haut/vers le bas. `199` est deux octaves plus haut. Marques opposées oblitérées : `198` = `1`. |
| `4#` / `7b` | Un demi-ton haut/bas. Les `##` et `bb` sont autorisés. |
| `0` | Repos |

Le même numéro signifie la même hauteur musicale partout où il apparaît : dans une mélodie, comme note de tête d'un accord ou comme basse.

En tonalité mineure, les nombres gardent la valeur des degrés de la gamme majeure de même tonique. La gamme mineure naturelle s’écrit `1 2 3b 4 5 6b 7b`. En A mineur, `3` donne C♯ et `3b` donne C. Aucun degré n’est abaissé automatiquement.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Lettres : noms de notes

L'éditeur peut afficher et éditer la même musique avec des noms de notes au lieu de numéros (vue cde ). Les lettres sont `c d e f g a h` ; `h` est B et `hb` est B♭, comme en allemand et dans une grande partie de l'Europe. Les lettres nues suivent la signature tonale musicale : en A majeur, `a h c d e f g` est A B C♯ D E F♯ G♯. Écrivez `♮` pour un naturel, `#` et `b` pour un tranchant ou un bémol absolu. Les marques d'octave `9` / `8` et chaque marque de rythme fonctionnent comme avec des nombres.

Les nombres sont la forme stockée d'un fichier TonalScript ; l'éditeur traduit entre les deux vues et le changement ne change jamais la musique. Choisissez celui que vous lisez le plus facilement à l'écran, mais écrivez les fichiers, et le AI répond, en chiffres : un fichier texte brut écrit en lettres ne joue pas (un `d` nu se lirait même comme l'accord d). Les frettes de lettres TAB telles que `{-dcaba}` sont l'exception et se lisent de la même manière dans un fichier.

<a id="3-rhythm"></a>

## 3. Rythme

Une note sans indication de durée vaut une noire. Les signes de durée s’écrivent après la hauteur.

| Écrire | Signification |
| --- | --- |
| `1` | Noire |
| `1_` `1__` `1___` | Huitième, seizième, 32e. Chaque `_` divise par deux la valeur. |
| `1'` | Pointillé : `1'` est un quart pointé, `1_'` un huitième pointé. |
| `1-` `1--` `1---` | Chaque `-` ajoute un quart : moitié, moitié pointillée, entier. |
| `1_ 1_~` | Liaison de prolongation: Le signe `~` se place sur la deuxième note, de même hauteur. |
| `(1_2_3_)` | Triplet : trois notes égales en un temps de deux. |
| `0` `0_` `0-` | Les repos prennent les mêmes marques. |
| `\|` | mesurer les lignes. `\|\|` est une double mesure. |

Les notes courtes écrites ensemble partagent une poutre : `1_2_3_4_`. Un espace démarre un nouveau groupe de poutres : `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Accords et harmonie

### Notes ensemble

Les notes entre parenthèses sonnent ensemble, écrites de haut en bas ou dans n'importe quel ordre : `[531]` est G E C dans C. La parenthèse prend après elle des marques de rythme : `[531]-` est une blanche.

### Symboles d'accords dans une portée musicale

Une lettre majuscule après `[` est un symbole d'accord sonore : `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Utilisez des racines internationales ( B est B naturel, Bb est B♭ ). Les lettres minuscules entre parenthèses sont des notes littérales uniquement dans la vue cde de l'éditeur ; dans un fichier, écrivez-les sous forme de nombres ( `[531]` ). L'accord majeur A avec une sixième ajoutée est écrit comme sa septième mineure sur la même basse, `[Am7/C]`, et non `[C6]`. Les orthographes courantes telles que `CM7`, `C^7`, `Cmin7`, `Cø7` et `C°7` sont acceptées.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Fonctions harmoniques

Une fonction nomme un accord par son rôle dans la tonalité. Les majuscules sont majeures, les minuscules mineures.

| Écrire | En C majeur |
| --- | --- |
| `T` `S` `D` | Tonique C, sous-dominante F, dominante G (majeure) |
| `t` `s` `d` | C mineur, F mineur, G mineur |
| `DD` / `SS` | Dominant de la dominante ( D majeur) / sous-dominante de la sous-dominante ( B♭ majeur) |
| `Tp` `Sp` `Dp` | Accords mineurs relatifs : A mineur, D mineur, E mineur |
| `TP` | A majeur |
| `Tg` `Dg` | Accords contre-relatifs : E mineur, B mineur |
| `N` / `n` | Un demi-ton plus haut : D♭ majeur / D♭ mineur |
| `Dv` | Diminué : B D F |
| `Dvv` | Septième diminué : B D F A♭. `DV` est le même accord. |

Comment chaque lettre après la première déplace l'accord :

| Lettre | D'un accord majeur | D'un accord mineur |
| --- | --- | --- |
| `p` / `P` | Descend la fondamentale d’une tierce mineure | Monte la fondamentale d’une tierce mineure |
| `g` / `G` | Monte la fondamentale d’une tierce majeure | Descend la fondamentale d’une tierce majeure |
| `N` / `n` | Monte la fondamentale d’un demi-ton | Monte la fondamentale d’un demi-ton |
| `v` | Monte la fondamentale d’une tierce majeure et forme un accord diminué | Garde la fondamentale et forme un accord diminué |
| `v` après `v` | ajoute la septième diminuée |  |

Une lettre majuscule donne un accord majeur, une petite un accord mineur. Règles :

- Un chemin comporte au maximum trois lettres, sans compter `v`.
- Seuls les `DD` et `SS` répètent une lettre. Un autre `T`, `S` ou `D` démarre un nouvel accord : `TSD` est composé de trois accords, `T S D`.
- Les lettres de relation ne se répètent pas : `Tpp` n'est pas un accord.
- Le rythme vient après le chemin : `T_` est un accord de croches, `T_S_D_` trois accords de croches.

Couleur et septièmes , écrites après le chemin :

| Écrire | Accord sur C |
| --- | --- |
| `T'` / `T"` | Accord de septième C E G B♭ ( C7 ) / septième majeure C E G B ( Cmaj7 ) |
| `T~` | Quatrième suspendu C F G |
| `T9` | Deuxième suspendue C D G |
| `T99` | C augmenté E G♯ |
| `T8` / `T88` | Abandonnez le voicing 2 / abandonnez le 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–Fonction–Basse ( SFB )

Un nombre avant la fonction est la note de tête  ; la corde est construite en dessous. Un numéro après la fonction est la basse  . Une figure à la fin choisit une inversion au lieu d'écrire la basse.

| Écrire | Résultat dans C |
| --- | --- |
| `5T` | C majeur avec G en haut : G E C |
| `19T` | C5 en haut : C5 G4 E4 |
| `5T1.` | G en haut, C4 écrit dans la basse |
| `19T18.` | C5 G4 E4 sur C3 |
| `T.` `T,` `T:` `T;` | Basse sur la racine, troisième, cinquième, septième |
| `T/` `T\` | Basse sur la deuxième, la quatrième |

Une figure place sa basse dans le registre le plus proche en dessous de l'accord. Un accord contient au plus quatre notes sonores.

Une note de tête en dehors d'une triade simple le complète : `4T` est une quarte suspendue ( C F G ), `7T` ajoute la septième majeure, `6T` joue l'accord sur 6 ( A mineur, écrit `6Tp` ) et `2T` conserve la tierce comme neuvième ajoutée ( C ). E G D ). Victoire des marques explicites : `2T9` est une seconde suspendue.

L'harmonie dure aussi longtemps que la première note de tête, sinon la première note de basse, sinon le rythme propre à la fonction (une noire par défaut).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Portées et couches

| Étiquette | personnel musical |
| --- | --- |
| `<1>` `<2>` `<3>` | Portées musicales générales, clé de sol, par ordre numérique |
| `<s>` `<a>` `<t>` `<b>` | Soprano, alto, ténor (aigus 8vb), basse |
| `<p>` puis `<rh>` et `<lh>` | Portée musicale pour piano à queue avec main droite et main gauche |
| `<g>` | Portée musicale de guitare avec TAB |
| `<d>` / `<r>` | Batterie / percussions à une ligne |

Un chiffre après la lettre désigne une autre portée musicale de ce type ( `<s2>`, `<rh2>` ). Un point ajoute une couche indépendante (voix) sur la même portée musicale : `<s.2>`, `<rh.2>`. Les balises d'instrument sur leur propre ligne choisissent le son : `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` et autres.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Couches continues

Un layer peut prendre ses basses sur un autre layer : écrivez `bass=` et le nom du layer dans le tag layer. Chaque fonction écrite sans note de tête, basse ou figure se place alors au-dessus de la note qui résonne dans cette couche de basse lorsqu'elle commence, et cette note de basse choisit l'inversion (tonique, tierce, quinte ou septième ; toute autre note conserve la position fondamentale). La couche joue trois voix supérieures en position rapprochée à partir du F3 vers le haut ; la couche de basse seule joue la basse.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Ici, le deuxième `T` se trouve au-dessus du E3 et devient `T,`. Un `D` au-dessus du septième ( F sous G ) lit V⁴₂. Les fonctions avec des nombres écrits ou un chiffre les conservent exactement. Écrivez `bass=` une fois ; les lignes ultérieures peuvent utiliser le simple `<rh.2>`. Le voicing intelligent ( `<voicing=full>` ) choisit toujours parmi les voicings de cette basse. Avec le Smart Voix et le `<doubling=omit>`, les voix supérieures ne répètent pas la classe de hauteur musicale de la note de basse, elles ne bougent donc jamais en octaves avec la basse : une triade conserve ses deux autres tonalités (sur une racine basse, une tierce et une quinte). Le `<fifth=omit>` laisse ensuite tomber la quinte uniquement là où il reste deux tons supérieurs, comme dans un accord de septième (troisième et septième).

Les étiquettes d'accords suivent partout la même règle : lorsque la basse d'une autre portée musicale est la septième d'un accord écrit, l'analyse lit le septième accord. Cela est également valable lorsque la voix intelligente laisse de côté la quinte de l'accord.

### Couches supérieures et appariement des mains de piano

Un calque supérieur est le miroir d'un calque continu : écrivez `top=` et le nom d'un calque. Chaque fonction écrite sans sa propre note de tête se place alors sous la note qui résonne dans cette couche lorsqu'elle démarre. Le calque nommé joue cette note de tête ; la couche supérieure joue un accord qu'une main peut atteindre en dessous : la basse dans la plage des basses (environ E2 – D3) et deux notes intérieures proches au-dessus de la basse, toutes en dessous de la note supérieure. Une fonction sans chiffre est en position racine ; les chiffres et les numéros de basse écrits choisissent toujours la basse. Une note de tête qui n'est pas un ton d'accord (une note de passage) ne fait que définir le registre. Là où repose la couche nommée, l’accord reste faible et joue lui-même chaque tonalité d’accord. Une couche prend soit `bass=`, soit `top=`.

Dans une portée musicale pour piano à queue ( `<p>` ), les deux mains s'associent sans attribut. Une fonction nue dans `<lh>` se trouve sous la note de la main droite exactement comme dans `top=`, et une fonction nue dans `<rh>` se trouve au-dessus de la note de la main gauche exactement comme dans `bass=`. Les couches sont appariées par numéro ( `<rh.2>` avec `<lh.2>` ). Là où les deux mains écrivent des fonctions, rien ne correspond. Les notes de tête écrites, les basses écrites et les accords entre parenthèses restent exactement tels qu'écrits. Écrivez `top=` ou `bass=` pour une autre couche, ou pour les parties d'orgue, de clavecin et de chœur, qui ne s'associent jamais automatiquement.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Ici, la main gauche joue G2 D3 G3 sous B4, C3 E3 G3 sous A4, D3 F♯3 A3 sous G4 et G2 D3 B3 sous F♯4, qui est une note en passant : l'accord reste une simple tonique.

Chaque portée musicale conserve sa propre chronologie. Les balises de mesure alignent les portées musicales : écrivez `<m2>` avant la deuxième mesure de chaque portée musicale, ou placez une ligne `<m2>` autonome avant les portées musicales de ce système.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Paroles, symboles d’accords et texte de partition

Les lignes de données suivent la portée musicale à laquelle elles appartiennent. Une cible après `:` nomme explicitement la portée musicale.

| Rangée | Signification |
| --- | --- |
| `<ly> …` | Paroles, une syllabe par note. `<ly:s>` cible la soprano, `<ly2:s>` est le couplet 2. `<ly^:s>` imprime la ligne au-dessus de la portée musicale. |
| `<ch> …` | Symboles d'accord affichés au-dessus de la portée musicale. Silencieux. |
| `<fn> …` | Fonctions affichées sous forme de chiffres romains sous la portée musicale inférieure. Silencieux. |
| `<tx> … </tx>` | Texte sur la partition, sur une seule ligne. |
| `<pd> …` | Pédale de sustain (piano) ou de laisser sonner (guitare), un marqueur par note. Données silencieuses. |
| `<tb:g1> …` | Guitare TAB pour portée musicale `g1` (section 11 ). |

Paroles de . Séparez les syllabes par des espaces et conservez les lignes de mesure de la musique. Un trait d'union final rejoint un mot ( `Morn- ing` ), `_` étend la syllabe précédente sur la note suivante et `*` saute une note. Un `^` après le couplet ( `<ly^:s>`, `<ly2^:s.2>` ) imprime cette rangée au-dessus de la portée musicale, comme pour un solo qui partage une portée musicale avec le chœur.

Tableaux d'accords . Dans une mesure d'accords uniquement, les accords divisent la mesure de manière égale : dans 4/4, `[C] [G]` met G sur le temps 3. Avec un maintien, un silence ou une marque de rythme dans la mesure, les accords utilisent le rythme des notes : un accord non marqué est une quarte, chaque `-` le tient une quart de plus et `0` est une quarte de repos, donc `[C] - - [G]` met G sur le temps 4. Le `·` cache un accord sur son rythme. Une ligne `<ch>` est uniquement une étiquette ; pour entendre des accords, écrivez-les dans une portée musicale.

Fonctions dans un diagramme. `<fn> T | D' T |` étiquettes I, V⁷, I dans C. Dans une rangée `<fn>`, `D` signifie la dominante ; dans une rangée `<ch>`, `D` est l'accord majeur D. Une rangée `<fn>` garde le même rythme qu'une rangée d'accords : `<fn> T - - D |` met I sur le temps 1 et V sur le temps 4, et `T_` ou `D__` raccourcit une fonction comme sur une portée musicale. Les parenthèses dans une rangée `<fn>` sont des symboles d'accord littéraux ; écrire des fonctions nues.

Texte de score . `<tx> rit. </tx>` sur sa propre ligne va sur la première mesure de la ligne musicale ci-dessus ; `<tx> <m5> a tempo </tx>` nomme la mesure. À l’intérieur d’une ligne musicale, il marque ce rythme. Les entrées d'ensemble telles que "Tutti", "Solo", " S solo" ou "Chor" sont imprimées en gras, et les directions de performance telles que "cresc.", "dim.", "rit.", "poco a poco cresc". ou "(cresc.)" en italique.

Pédale . Une rangée de `<pd>` contient une marque par attaque de note : `P` appuie sur la pédale de sustain sur cette note (réécrite pendant qu'elle est enfoncée, elle change de pédale), `*` la relâche après cette note et `-` la laisse telle quelle. `|` peut séparer les mesures. Sur un piano, les deux mains partagent la pédale et elle s'imprime comme Ped. supports; sur une portée musicale de guitare, la même rangée laisse sonner les notes. La lecture, l'exportation du MIDI et la sortie du MIDI le suivent (CC64). Cela ne change jamais les notes. Sur l'orgue, le clavecin et autres claviers sans pédale de sustain, la rangée est conservée mais cachée et silencieuse.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

Lignes multilignes. Une ligne de paroles, d'accords ou de pédales fermée par sa propre balise et une barre oblique peut s'enrouler sur plusieurs lignes et se lire comme une seule ligne : `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Les balises de la portée musicale ne se ferment jamais. Une ligne TAB s'enroule sans balise de fermeture : une ligne non balisée directement en dessous qui commence par une forme TAB continue la même ligne (section 11 ).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Forme et reprises

| Écrire | Signification |
| --- | --- |
| `\|: … :\|` | Répéter une fois (deux passes) |
| `:\|*3` | Trois passes en tout ( 2–16 ) |
| `\|>` … `:\|` | Première fin. La deuxième terminaison suit le signe de répétition ; `>\|` ferme une deuxième terminaison plus longue, `>\|\|` avec un support fermé. |
| `%` | Répéter la mesure précédente, seul dans sa mesure |
| `\|\|` | Double mesure |
| `<m8><d.c. al fine>` | Saute à une mesure : `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Coupe A de la mesure 1. `@[>ABBA]` définit l'ordre de lecture. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

Une note liée ( `~` ) sur la première note de la deuxième fin continue la note écrite avant la première fin, et non la dernière note de la première fin. Ici, les deux terminaisons contiennent le C de la deuxième mesure :

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Signes d’octave

`<+8>` joue la musique suivante de cette portée musicale une octave plus haut et tire 8va ; `<-8>` une octave plus bas avec 8vb. `<+0>` revient au registre normal. Les panneaux se remplacent et ne s'empilent jamais ; ils n'ont pas de balise de fermeture.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articulation et expression

Une liaison de phrasé entoure deux notes ou plus dans des étoiles simples. Toute autre marque est un préfixe d'accolade écrit directement avant la note, l'accord ou la fonction qu'il marque. Pile de préfixes : `{mf}{st}1`, `{p}*1_2_ 3*`.

| Écrire | Signification |
| --- | --- |
| `*1_2_ 3*` | insulte de phrasé |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, accent, marcato, point d'orgue |
| `{ppp}` … `{fff}` | Dynamique: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dynamique éditoriale : joue comme le simple et s'imprime entre parenthèses |
| `3 {br}4` | Marque de souffle après 3 : écrivez-la avant la note qui suit la respiration |
| `3 {cs}4` | Césure après 3, écrit de la même manière |
| `{ap}[531]` | Accord arpégé |
| `{2}1` `{32}1` | Notes d'agrément avant la note |
| `{tr}3` | Trille avec le voisin supérieur de la gamme ; `{tr#}` / `{trb}` le modifier |
| `{mo}` / `{mo/}` | Mordant supérieur/inférieur |
| `{tm}` `{tm/}` `{tm//}` | Tremolo en 32ème, huitième, seizième |
| `{tn}5` / `{tn/}5` | Virage / virage inversé ; `{tn#}` / `{tnb}` modifient le voisin supérieur |
| `{cr}1` … `{/cr}4` | Épingle à cheveux crescendo ; `{/cr}` le ferme avant la note où il s'arrête |
| `{dim}1` … `{/dim}4` | Epingle à cheveux Diminuendo, fermée de la même manière |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Dynamique d'accent sur une note ; `{fp}` continue le piano |
| `{fe}0` `{f}0` | Un point d'orgue ou une dynamique sur un repos |
| `{ca}4` / `{(ca)}4` | Courtoisie accidentelle, claire ou entre parenthèses ; le son est inchangé |
| `{f0}` … `{f5}` | Numéro de doigt (chaîne ouverte 0 =); sur un accord, un chiffre par note à partir du bas : `{f1-4}[135]` |
| `{s1}` … `{s6}` | Numéro de chaîne encerclé ; `{f2}{s3}5` combine les deux |
| `·` `·_` `·'` | Repos invisible : conserve le temps d'une couche et n'imprime rien |

Les accents sont joués plus fort et les notes saccadées deux fois moins longtemps. Une épingle à cheveux se termine également avant la prochaine dynamique ou épingle à cheveux de sa partie. Une dynamique résonne dans sa propre voix ; une voix sans dynamique propre suit les marques des autres voix sur sa portée musicale. `<groove=swing>` ou `<groove=inegal>` modifie les performances, pas la notation. Swing retarde chaque note qui commence sur une croche décalée, également après une note pointée, une égalité de note ou un silence.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

Gammes . Un rapprochement après la dernière note transforme `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` ou `{fe}` en une plage sur chaque note jusqu'au plus proche : `{st}1 2 3 4{/st}`. Un préfixe sans son propre plus proche marque toujours une note. Les plages peuvent croiser des mesures et s'empiler : `{st}{ac}1 2{/ac} 3{/st}`. Les dynamiques n'ont pas de forme de plage, puisqu'une dynamique dure jusqu'à la suivante.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

Les notes de repère sont jouées mais pas chantées, comme une introduction écrite dans une portée musicale vocale. `{cu}`… `{/cu}` les imprime en taille normale et `{cu-}`… `{/cu-}` en petite taille. Ils jouent au piano, Chimera ne les chante jamais et les lignes de paroles les sautent, donc les paroles n'ont pas besoin de `*` pour eux. Lorsque les notes de repère chevauchent les notes chantées, écrivez-les dans un autre calque ( `<s.2>` ).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` et `{cs}` appartiennent à la note précédente de la portée musicale et nécessitent une note après elles ; ils ne changent pas le timing. Un passage de chœur avec des paroles tempo, une dynamique éditoriale, un souffle, une césure et des paroles au dessus de la portée musicale :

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

## 10. Batterie et percussions

`<d>` est un kit de batterie, `<r>` une portée musicale à percussion à une ligne. Chaque instrument est une lettre ; les numéros 1–9 tapent les mêmes lettres.

| tonalité | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lettre | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Son | coup de pied | piège | charleston fermé | tom grave | milieu de tom | tom aigu | accident | monter | charleston ouvert |

Les majuscules ajoutent un accent ( `S` ). `[kx]` frappe ensemble, `(k_s_x_)` est un triolet, `{s}s` un coup de grâce, `{tm}s` un roulement et `0` un repos. Le `·` garde un rythme silencieux sans faire de pause. Sur `<r>`, `t` est un tambourin. `<ly:d>` écrit du collage tel que `R L R L`. Autres frappes : caisse claire fantôme `sb`, cross-stick `s#`, grosse caisse acoustique `k̶`, charleston à pédale `x̶` et sonnette ride `r̸`.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tablature de guitare

Une rangée TAB contient des cordes et des frettes exactes. Une forme entre accolades répertorie les chaînes de la plus basse (chaîne 6 ) à la plus haute (chaîne 1 ) ; `-` laisse une chaîne silencieuse, `x` est une attaque silencieuse. Les frettes 0–11 sont des `0123456789AB` ; un point au dessus ajoute 12. La durée suit les accolades.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

Les `<tuning=E2 A2 D3 G3 B3 E4>` et `<capo=2>` règlent l'instrument avant le TAB. Dans la vue cde, les mêmes frettes sont écrites avec des lettres ( `{-dcaba}` ). La grammaire complète du TAB, y compris les luths et les cours couplés, se trouve dans la référence TAB de l'éditeur.

Une ligne TAB peut être renvoyée à la ligne : une ligne directement en dessous qui commence par une forme continue la ligne sans nouvelle balise. Une accolade courte telle que `{ff}` ou `{2}` au début d'une ligne est une expression ou un préfixe de grâce, pas une forme.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Deux points ci-dessus ajoutent 24. Un nombre devant une forme épingle cette note à ces chaînes : `<tb:g1> 1{----1-} 3{----5-} |`.

Sur une portée musicale de guitare, les numéros de doigts et de cordes (section 9 ) guident le TAB automatique : `{f0}` demande une corde à vide, `{f1}` – `{f4}` pour une note frettée et `{sN}` pour une corde N. Les positions écrites TAB ne sont pas déplacées.

<a id="12-document-options"></a>

## 12. Options du document

| Étiquette | Effet |
| --- | --- |
| `<voicing=full>` | Voix intelligente : les fonctions choisissent une voix douce menant à une phrase. Les notes de haut et de basse écrites restent fixes. |
| `<voicing=off>` | Par défaut : chaque fonction utilise son voicing proche sous sa note de tête. |
| `<fifth=omit>` / `<fifth=keep>` | La voix intelligente peut supprimer la quinte parfaite / la conserver |
| `<doubling=omit>` / `<doubling=allow>` | Pas de cours de pitch musical répétés dans les voix intérieures / doubles autorisés |
| `<third=omit>` | Voix des accords de puissance |
| `<temperament=just>` | Réglage de la lecture : `equal` (par défaut), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 en Hz, 380–480 (440 par défaut) |

Sans ces balises de tonalité, la voix complète conserve les accords complets. Une fois que vous en avez écrit un, écrivez à la fois `fifth` et `doubling` pour que le résultat soit explicite.

<a id="13-typed-and-displayed-forms"></a>

## 13. Notation saisie et notation affichée

L'éditeur affiche certaines marques sous forme de symboles combinant. Les deux orthographes signifient la même chose et les fichiers peuvent utiliser l'une ou l'autre.

| Tapé | Affiché |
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

Une altération est stockée comme un trait combiné dans la position accidentelle, quel que soit l'ordre dans lequel elle a été saisie : `4#9`, `49#` et `4̇#` deviennent tous `4̸̇` ; `3b9` devient `3̶̇`. Pour rechercher des dièses ou des bémols dans un fichier enregistré, recherchez le trait (U+ 0338 dièse, U+ 0336 bémol). Le texte collé sous forme Unicode composée, tel que `ḃ` ou `ḅ`, se lit comme `b` avec le point d'octave de combinaison.

<a id="14-retired-spellings"></a>

## 14. Anciennes écritures

Ces formes plus anciennes ne sont pas de la grammaire ; ne les écrivez pas. L'éditeur les convertit une fois à l'ouverture d'un ancien fichier.

| Vieux | Actuel |
| --- | --- |
| `<title="…">`, `<composer="…">` | `# Title`, `### Composer` |
| `<tab> … </tab>` | `<tb:g1> …` |
| `<C:s1>`, `<L>`, `<s1-ly>` | `<ch:s1>`, `<ly>`, `<ly:s1>` |
| `</+8>`, `</-8>` | `<+0>` |
| `**…**`, `***…***` | `{ac}`, `{st}` avant chaque note (les anciennes étoiles sont supprimées avec un avis) |
| `:\|x3`, `:\|×3` | `:\|*3` (l'ancienne forme est toujours jouée mais n'est pas réécrite) |
| Lignes de commentaires `#` | lignes de texte brut |

<a id="15-writing-a-correct-script"></a>

## 15. Écrire un script correct

Cette section rassemble les erreurs que les gens et les assistants AI commettent le plus souvent, avec la règle qui évite chacune d'entre elles.

### Dans quelle octave se trouve un nombre

Les nombres simples `1` – `7` se situent sur une octave : ils commencent sur la note tonique de la tonalité musicale au niveau ou au-dessus du milieu C ( C4 ) et restent en dessous de C5. `8` et `9`, après un numéro, le déplacent vers le bas ou vers le haut d'une octave ; ce ne sont jamais des degrés d’échelle.

| tonalité | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| A mineur ( `<1=Am>` ) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Aucune portée musicale ne change le registre à votre place : `1` sur `<b>` ou `<lh>` a la même hauteur musicale que `1` sur `<s>`. Écrivez la basse et la main gauche avec `8` ou `88`. Gammes typiques, en tonalité - numéros C : soprano `1` – `59` ( C4 – G5 ), alto `58` – `29` ( G3 – D5 ), ténor `18` – `5` ( C3 – G4 ), basse `388` – `1` ( E2 – C4 ); piano main gauche à propos de `188` – `1` ( C2 – C4 ). Les symboles d'accords écrits dans une portée musicale ( `[C]`, `[Am]` ) sonnent autour du milieu C sur chaque portée musicale, donc une main gauche ou une basse est écrite avec des chiffres à la place.

### Compter une mesure

Comptez chaque mesure en noires. Il doit être égal à la signature rythmique : 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Seul l'anacrusis `<m0>` est plus court.

| mesure en 4/4 | Compter |  |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | correct |
| `3- 2 1-` | 2 + 1 + 2 = 5 | un battement de trop |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | correct |

Dans 6/8, un temps est une quarte pointée : `1' 2'`, `1_2_3_ 4_5_6_` et `1--` sont des mesures complètes.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Des paroles qui correspondent

Dans chaque mesure, les syllabes plus `_` et `*` doivent être égales aux notes de cette mesure ; les silences et la deuxième note d'une note liée ne prennent aucune syllabe. Gardez les lignes de mesure de la musique dans la rangée des paroles. Le coréen, le japonais et le chinois prennent un caractère par note, séparés par des espaces.

### Fins

`|>` ne marque que le début de la première fin, qui se termine par `:|`. La deuxième fin commence juste après ce signe de répétition et n'a pas de marque d'ouverture : `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Seule une seconde fin plus longue qu'une mesure nécessite `>|` (ou `>||` ) à sa fin. Une note liée à la deuxième terminaison ( `~` sur sa première note) continue la note précédant `|>`.

### Guitare

Une ligne TAB est toute la partie guitare : elle imprime la notation et TAB et elle sonne. N'écrivez pas à nouveau les mêmes accords dans une ligne de portée musicale du `<g>`, sinon la guitare les jouera deux fois. Dans une forme, `-` est une corde qui n'est pas jouée et `x` est un coup sourd et percussif : un accord D ouvert est `{--0232}`, et non `{xx0232}`.

### Une courte liste de contrôle

1. Une ligne de réglages avec tempo, signature rythmique et tonalité ; la tonalité mineure se termine par `m`.
2. Chaque ligne musicale commence par son étiquette de portée musicale ; `<p>`, `<guitar>` et `<drum>` sont seuls sur leur gamme.
3. Chaque mesure de chaque portée musicale s'additionne à la signature rythmique, et toutes les portées musicales d'un système ont le même nombre de mesures.
4. La basse et la main gauche utilisent `8` ou `88` ; les voix gardent leur ordre et leur portée.
5. En tonalité mineure, `3b`, `6b` et `7b` pour le mineur naturel ; `7` uniquement pour le ton principal.
6. Les paroles s’adaptent aux notes mesure par mesure.
7. Rien de la section 14.

---

Grammaire TonalScript © 2026 le projet TonalScript. Ce document est sous licence [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Vous pouvez le partager et l'adapter, également commercialement, avec attribution. Les noms « TonalScript » et « TonalPad » ne sont pas sous licence.
