# Grammaire de TonalScript

[Version originale en anglais](GRAMMAR.md)

TonalScript permet d’écrire la musique en texte brut : mélodie, rythme, harmonie, paroles, grilles d’accords, tablature de guitare et batterie. Un fichier TonalScript se lit dans n’importe quel éditeur de texte, s’écrit à la main ou avec un assistant IA, et s’ouvre dans l'[éditeur TonalScript](https://app.tonalscript.com/?lang=fr), qui en donne la partition et le son.

Voici la grammaire actuelle, celle de TonalScript 0.25.19 (décembre 2026). C’est la seule : une écriture qui n’est pas décrite ici n’est pas du TonalScript. Chaque exemple complet présenté dans un bloc `tonalscript` a été vérifié avec le moteur TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Sommaire : [Document](#1-document) · [Hauteur](#2-pitch) · [Rythme](#3-rhythm) · [Accords et harmonie](#4-chords-and-harmony) · [Portées](#5-staves-and-layers) · [Paroles, accords et texte](#6-lyrics-chord-charts-and-score-text) · [Forme](#7-form-and-repeats) · [Signes d’octave](#8-octave-signs) · [Expression](#9-articulation-and-expression) · [Batterie](#10-drums-and-percussion) · [Tablature de guitare](#11-guitar-tab) · [Options](#12-document-options) · [Formes affichées](#13-typed-and-displayed-forms) · [Écrire un script correct](#14-writing-a-correct-script)

<a id="1-document"></a>

## 1. Document

Un document est une suite de lignes. Les balises s’écrivent entre chevrons : `<tempo=84>`, `<s>`, `<ly>`.

| Ligne | Signification |
| --- | --- |
| `# Title` | Titre. `## Subtitle` (sous-titre), `### Composer` (compositeur), `#### Lyricist` (parolier), `##### Arranger` (arrangeur) et `###### Copyright` fonctionnent de la même façon : écrivez le nom seul, un niveau par ligne. La première ligne de chaque niveau est retenue. |
| `<tempo=84> <4/4> <1=C>` | Réglages : tempo à la noire, chiffrage de mesure et tonalité. |
| `<m1>` | Commence la mesure 1 et un nouveau système. `<m2>`, `<m3>` … commencent les mesures suivantes. |
| `<s> 1 2 3 5 \|` | Une ligne de musique : une balise de portée, puis des notes. |
| toute autre ligne de mots | Texte simple. Il n’est jamais joué et n’apparaît pas dans la partition. |

Une ligne de notes sans balise continue la portée de la ligne placée juste au-dessus. Après une ligne vide ou une ligne de mots, c’est du texte simple, comme les notes écrites après une balise qui reste seule, par exemple `<drum>`. Une telle ligne n’est pas jouée et l’éditeur la signale dans un message. Commencez chaque ligne de musique par sa balise de portée et ne mettez pas de notes dans les paragraphes de texte.

### Réglages

- **Tempo** `<tempo=84>` : noires par minute, de 30 à 240. Une indication de tempo en toutes lettres peut précéder le nombre ou figurer seule : `<tempo=Allegro 120>` imprime *Allegro* en gras avec ♩ = 120, et `<tempo=Andante mosso>` imprime les mots et garde le tempo en cours (60 au début du morceau). Le texte commence par une lettre ; un nombre placé à la fin est toujours le tempo : écrivez donc « Tempo I », et non « Tempo 1 ».
- **Chiffrage de mesure** `<3/4>`, `<6/8>` : numérateur de 1 à 16, dénominateur 2, 4, 8 ou 16. `<4/4=C>` imprime le signe C de la mesure à quatre temps et `<2/2=C/>` le C barré (¢) de la mesure à deux temps ; le signe ne change que l’impression.
- **Tonalité** `<1=C>`, `<1=F#>`, `<1=Bb>` ; les tonalités mineures se terminent par `m` : `<1=Am>`, `<1=C#m>`.

Un réglage placé après une balise de mesure s’applique à partir de cette mesure, sur toutes les portées : `<m5><tempo=90><3/4><1=G>`. Après une ligne vide et avec une ligne de portée juste en dessous, une telle ligne fait aussi commencer le passage à cette mesure, comme une ligne `<m5>` seule : une voix ou une ligne de paroles écrite là pour la première fois, par exemple `<s.2>`, commence à la mesure 5. Entre les lignes d’un même passage, elle ne change que le réglage.

### Levée

`<m0>` est une mesure de levée (anacrouse), avec sa durée réelle. `<m1>` la suit. Une ligne de batterie commence à `<m1>`, ou bien elle écrit la levée sous la forme d’un silence de même durée, par exemple `<d> 0_ | x x x x |`. Les frappes de batterie dans la levée ne sont pas prises en charge.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Sauts de page

`<page>` commence une nouvelle page à la première mesure écrite après elle. Écrivez cette balise seule sur sa ligne, au-dessus du `<mN>` de la mesure, ou dans une ligne de musique, avant la mesure. Elle n’agit que sur la mise en page dans Paper View, à l’impression et en PDF : les notes, le rythme, les numéros de mesure et la lecture restent les mêmes. Une nouvelle page commence toujours aussi un nouveau système. Une balise `<page>` placée avant la première mesure ou après la dernière n’a aucun effet.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Plusieurs morceaux dans un script

Un `# Title` écrit sous de la musique commence un autre morceau lorsque la musique repart du début : les lignes sous le titre fixent un chiffrage de mesure, un tempo ou une tonalité, ou bien une portée qui contient déjà de la musique est réécrite sans numéro de mesure ou à partir d’un numéro antérieur.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

Le morceau du dessus se termine par une barre finale. Le nouveau morceau commence sur un nouveau système, avec ses propres lignes de titre et de noms `#`–`#####`, et affiche de nouveau sa tonalité, son chiffrage de mesure et son tempo ; la ligne de copyright `######` vaut pour tout le script. Écrivez `<page>` au-dessus du titre pour passer à une nouvelle page. Un `<mN>` désigne une mesure unique dans tout le script ; la numérotation continue donc d’un morceau à l’autre. L’éditeur écrit `<mN>` sous le titre suivant et renumérote ce morceau quand la musique qui précède s’allonge ou raccourcit ; la partition imprimée, elle, compte chaque morceau à partir de 1. La tonalité, le chiffrage de mesure et le tempo restent valables jusqu’à ce que le nouveau morceau écrive les siens. Les reprises, les D.C. et D.S. et les nuances ne débordent jamais sur un autre morceau. Tous les morceaux partagent les portées du script.

Une ligne `# ` est toujours un titre ou un nom, jamais une remarque. Écrivez vos remarques comme de simples lignes de texte, sans `#`.

<a id="2-pitch"></a>

## 2. Hauteur

### Chiffres : degrés de la tonalité

`1`–`7` sont les degrés de la gamme majeure construite sur la tonique, `0` est un silence. En do majeur, `1` est C4 (le do central).

| Écrivez | Signification |
| --- | --- |
| `1 2 3 4 5 6 7` | En do majeur : C D E F G A B (do ré mi fa sol la si) |
| `19` / `18` | Une octave plus haut / plus bas. `199` monte de deux octaves. Chaque signe supplémentaire déplace d’une octave de plus : `1888` descend de trois octaves. Les signes contraires s’annulent : `198` = `1`. |
| `4#` / `7b` | Un demi-ton plus haut / plus bas. `##` et `bb` sont permis. |
| `0` | Silence |

Un même chiffre désigne la même hauteur partout où il apparaît : dans une mélodie, comme note supérieure d’un accord ou comme basse.

**Les tonalités mineures s’écrivent littéralement.** Les chiffres restent les degrés du mode majeur de même tonique ; la gamme mineure naturelle s’écrit donc `1 2 3b 4 5 6b 7b`. En la mineur, un `3` seul est C♯ et `3b` est C. Rien n’est abaissé automatiquement.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Lettres : noms des notes

L’éditeur peut afficher et modifier la même musique avec des noms de notes à la place des chiffres (affichage **cde**). Les lettres minuscules s’écrivent à l’allemande, `c d e f g a h` : `h` est B (si) et `hb` est B♭ (si bémol). Les noms d’accords en majuscules restent internationaux : `[B]` est si majeur et `[Bb]` si bémol majeur. Les lettres seules suivent l’armure : en la majeur, `a h c d e f g` donne A B C♯ D E F♯ G♯. Écrivez `♮` pour un bécarre, `#` et `b` pour un dièse ou un bémol absolu. Les signes d’octave `9`/`8` et tous les signes de rythme fonctionnent comme avec les chiffres.

Un fichier TonalScript est enregistré en chiffres ; l’éditeur convertit d’un affichage à l’autre et ce changement ne modifie jamais la musique. Choisissez à l’écran celui que vous lisez le plus facilement, mais écrivez les fichiers, et les réponses d’une IA, en chiffres : un fichier texte écrit en lettres n’est pas joué (un `d` seul serait même lu comme l’accord d). Les lettres qui indiquent les cases d’une tablature, comme `{-dcaba}`, sont l’exception : elles se lisent de la même façon dans un fichier.

<a id="3-rhythm"></a>

## 3. Rythme

Une note sans signe est une noire. Les signes suivent la hauteur.

| Écrivez | Signification |
| --- | --- |
| `1` | Noire |
| `1_` `1__` `1___` | Croche, double croche, triple croche. Chaque `_` divise la durée par deux. |
| `1'` | Note pointée : `1'` est une noire pointée, `1_'` une croche pointée. |
| `1-` `1--` `1---` | Chaque `-` ajoute une noire : blanche, blanche pointée, ronde. |
| `1_ 1_~` | Liaison de prolongation : `~` marque la note d’arrivée, qui répète la même hauteur. |
| `(1_2_3_)` | Triolet : trois notes égales dans la durée de deux. |
| `(!1_2_3_)` | Le même triolet, imprimé sans crochet ni chiffre. `!` convient à tous les n-olets. |
| `0` `0_` `0-` | Les silences prennent les mêmes signes. |
| `\|` | Barre de mesure. `\|\|` est une double barre. |

Les notes brèves écrites sans espace sont reliées par une même ligature : `1_2_3_4_`. Un espace commence un nouveau groupe : `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Accords et harmonie

### Notes simultanées

Les notes entre crochets sonnent ensemble ; écrivez-les de haut en bas ou dans n’importe quel ordre : `[531]` donne G E C en do majeur. Les signes de rythme se placent après le crochet : `[531]-` est une blanche.

### Symboles d’accords sur une portée

Une majuscule après `[` est un symbole d’accord qui sonne : `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Utilisez les noms internationaux des fondamentales (B est si bécarre, Bb est si bémol). Les minuscules entre crochets ne sont des notes littérales que dans l’affichage cde de l’éditeur ; dans un fichier, écrivez-les en chiffres (`[531]`). Un accord majeur avec sixte ajoutée s’écrit comme l’accord mineur septième sur la même basse, `[Am7/C]`, et non `[C6]`. Les graphies courantes comme `CM7`, `C^7`, `Cmin7`, `Cø7` et `C°7` sont acceptées.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Fonctions harmoniques

Une fonction nomme un accord d’après son rôle dans la tonalité. Une majuscule indique un accord majeur, une minuscule un accord mineur. Les lettres suivent la théorie fonctionnelle allemande.

| Écrivez | En do majeur |
| --- | --- |
| `T` `S` `D` | Tonique C, sous-dominante F, dominante G (accords majeurs) |
| `t` `s` `d` | Do mineur, fa mineur, sol mineur |
| `DD` / `SS` | Dominante de la dominante (ré majeur) / sous-dominante de la sous-dominante (si bémol majeur) |
| `Tp` `Sp` `Dp` | Accords relatifs (*Parallelklang*) mineurs : la mineur, ré mineur, mi mineur |
| `TP` | La majeur |
| `Tg` `Dg` | Accords contre-relatifs (*Gegenklang*) : mi mineur, si mineur |
| `N` / `n` | Un demi-ton plus haut : ré bémol majeur / ré bémol mineur |
| `Dv` | Accord diminué : B D F |
| `Dvv` | Septième diminuée : B D F A♭. `DV` est le même accord. |

Voici comment chaque lettre qui suit la première transforme l’accord :

| Lettre | À partir d’un accord majeur | À partir d’un accord mineur |
| --- | --- | --- |
| `p` / `P` | fondamentale une tierce mineure plus bas | fondamentale une tierce mineure plus haut |
| `g` / `G` | fondamentale une tierce majeure plus haut | fondamentale une tierce majeure plus bas |
| `N` / `n` | fondamentale un demi-ton plus haut | fondamentale un demi-ton plus haut |
| `v` | fondamentale une tierce majeure plus haut, accord diminué | même fondamentale, accord diminué |
| `v` après `v` | ajoute la septième diminuée | |

Une lettre de relation majuscule donne un accord majeur, une minuscule un accord mineur. Règles :

- Une fonction compte au plus trois lettres, sans compter `v`.
- Seuls `DD` et `SS` répètent une lettre. Un autre `T`, `S` ou `D` commence un nouvel accord : `TSD` représente trois accords, `T S D`.
- Les lettres de relation ne se répètent pas : `Tpp` n’est pas un accord.
- Le rythme s’écrit après toutes les lettres : `T_` est un accord d’une croche, `T_S_D_` trois accords d’une croche.

**Couleurs et septièmes**, à écrire après les lettres de la fonction :

| Écrivez | Accord sur C |
| --- | --- |
| `T'` / `T"` | Accord de septième C E G B♭ (C7) / de septième majeure C E G B (Cmaj7) |
| `T~` | Quarte suspendue C F G |
| `T9` | Seconde suspendue C D G |
| `T99` | Accord augmenté C E G♯ |
| `T8` / `T88` | Voicing drop 2 / drop 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–fonction–basse (SFB)

Un chiffre avant la fonction est la **note supérieure** ; l’accord se construit en dessous. Un chiffre après la fonction est la **basse**. Un signe de renversement placé à la fin choisit le renversement sans que vous écriviez la basse.

| Écrivez | Résultat en do majeur |
| --- | --- |
| `5T` | Accord de do majeur avec G en haut : G E C |
| `19T` | C5 en haut : C5 G4 E4 |
| `5T1.` | G en haut, C4 écrit à la basse |
| `19T18.` | C5 G4 E4 au-dessus de C3 |
| `T.` `T,` `T:` `T;` | Basse sur la fondamentale, la tierce, la quinte, la septième |
| `T/` `T\` | Basse sur la seconde, la quarte |

Un signe de renversement place la basse dans le registre le plus proche sous l’accord. Un accord a au plus quatre notes réelles.

Une note supérieure étrangère à l’accord parfait simple le complète : `4T` est une quarte suspendue (C F G), `7T` ajoute la septième majeure, `6T` joue l’accord sur 6 (la mineur, écrit `6Tp`) et `2T` garde la tierce et devient une neuvième ajoutée (C E G D). Les signes explicites l’emportent : `2T9` est une seconde suspendue.

L’harmonie dure aussi longtemps que la première note supérieure ; à défaut, que la première note de basse ; sinon, elle suit le rythme de la fonction elle-même (une noire par défaut).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Portées et voix

| Balise | Portée |
| --- | --- |
| `<1>` `<2>` `<3>` | Portées générales en clé de sol, dans l’ordre des numéros |
| `<s>` `<a>` `<t>` `<b>` | Soprano, alto, ténor (clé de sol 8vb), basse |
| `<p>` puis `<rh>` et `<lh>` | Double portée de piano, main droite et main gauche |
| `<g>` | Portée de guitare avec tablature |
| `<d>` / `<r>` | Batterie / percussion sur une ligne |

Un numéro après la lettre désigne une autre portée du même type (`<s2>`, `<rh2>`). Un point ajoute une voix indépendante sur la même portée : `<s.2>`, `<rh.2>`. Les balises d’instrument, seules sur leur ligne, choisissent le son : `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` et d’autres. Sur une portée `<g>`, l’instrument fixe aussi le nom, la clé, l’accord et le style de la tablature : `<g> <lute>` affiche des lettres françaises, `<g> <theorbo>` des chiffres italiens, et un instrument mélodique comme `<g> <cello>` n’a pas de tablature.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Les deux mains

Les deux mains d’un instrument à clavier (`<rh>` et `<lh>`) s’associent d’elles-mêmes. Cela vaut pour tous les instruments joués à deux mains : piano, piano électrique, orgue, clavecin et les autres. Écrivez des notes dans une main et des fonctions seules dans l’autre. Une fonction seule n’a ni note supérieure écrite ni basse écrite.

Une fonction à la main gauche se place sous la note de la main droite. La main gauche joue un accord à sa portée : la basse dans le registre grave (environ E2–D3) et, juste au-dessus, deux notes intérieures rapprochées, le tout sous la note de la main droite.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Ici, la main gauche joue G2 D3 G3 sous B4, C3 E3 G3 sous A4, D3 F♯3 A3 sous G4, et G2 D3 B3 sous F♯4, qui est une note de passage : l’accord reste une simple tonique.

Une fonction à la main droite se place au-dessus de la note de la main gauche. Cette note de basse choisit le renversement (fondamentale, tierce, quinte ou septième ; toute autre note garde l’état fondamental), la main droite joue trois voix supérieures en position serrée à partir de F3, et la main gauche joue seule la basse.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Ici, le deuxième `T` se trouve au-dessus de E3 et devient `T,`. Un `D` au-dessus de sa septième (F sous un accord de G) s’analyse comme V⁴₂.

- Sous une note supérieure, une fonction sans signe de renversement est à l’état fondamental ; un signe de renversement ou un chiffre de basse écrit choisit toujours la basse. Une note supérieure étrangère à l’accord (une note de passage) ne fixe que le registre.
- Quand l’autre main a un silence, l’accord reste dans le grave et joue lui-même toutes ses notes.
- Les voix s’associent par numéro (`<rh.2>` avec `<lh.2>`) ; si l’autre main n’a pas de voix de ce numéro, c’est sa première voix qui sert. Quand les deux mains écrivent des fonctions, rien ne s’associe.
- Les notes supérieures écrites, les basses écrites, les signes de renversement et les accords entre crochets restent exactement tels qu’ils sont écrits.

Smart voicing (`<voicing=full>`) continue de choisir parmi les dispositions possibles au-dessus d’une basse. Avec Smart voicing et `<doubling=omit>`, les voix supérieures ne reprennent pas la note de la basse, à quelque octave que ce soit, et n’avancent donc jamais en octaves avec elle : un accord de trois notes garde ses deux autres notes (au-dessus de la fondamentale, la tierce et la quinte). `<fifth=omit>` supprime alors la quinte seulement s’il reste deux notes supérieures, comme dans un accord de septième (tierce et septième).

Les symboles d’accords suivent partout la même règle : quand la basse d’une autre portée est la septième d’un accord écrit, l’analyse lit l’accord de septième. C’est aussi le cas quand Smart voicing omet la quinte de l’accord.

### Autres portées : `bass=` et `top=`

Les portées qui ne sont pas les deux mains d’un même instrument ne s’associent jamais d’elles-mêmes : voix d’un chœur, portées numérotées, voix de guitare. Dans ce cas, nommez dans la balise la voix à suivre. `bass=` place chaque fonction seule au-dessus de la note qui sonne dans la voix nommée, comme une main droite au-dessus de la gauche ; `top=` la place sous la note qui sonne dans la voix nommée, comme une main gauche sous la droite.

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

Écrivez l’attribut une seule fois ; les lignes suivantes de cette voix utilisent la balise simple. Une voix prend soit `bass=`, soit `top=`. Entre deux mains, l’attribut n’est nécessaire que pour une association différente de celle qui est automatique.

Chaque portée suit son propre déroulement. Les balises de mesure alignent les portées : écrivez `<m2>` avant la deuxième mesure de chaque portée, ou placez une ligne `<m2>` seule avant les portées de ce système.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Paroles, grilles d’accords et texte dans la partition

Les lignes de données suivent la portée à laquelle elles se rapportent. Un nom placé après `:` désigne explicitement cette portée.

| Ligne | Signification |
| --- | --- |
| `<ly> …` | Paroles, une syllabe par note. `<ly:s>` désigne le soprano, `<ly2:s>` est le couplet 2. `<ly^:s>` imprime la ligne au-dessus de la portée. |
| `<ch> …` | Symboles d’accords affichés au-dessus de la portée. Ligne muette. |
| `<fn> …` | Fonctions affichées en chiffres romains sous la portée du bas. Ligne muette. |
| `<tx> … </tx>` | Texte dans la partition, sur une seule ligne. |
| `<pd> …` | Pédale de sustain (piano) ou laisser vibrer (guitare), un signe par note. Données muettes. |
| `<tb:g1> …` | Tablature de guitare pour la portée `g1` (section 11). |

**Paroles.** Séparez les syllabes par des espaces et gardez les barres de mesure de la musique. Un trait d’union à la fin d’une syllabe la relie à la suite du mot (`Morn- ing`), `_` prolonge la syllabe précédente sur la note suivante et `*` saute une note. Un `^` après le numéro de couplet (`<ly^:s>`, `<ly2^:s.2>`) imprime cette ligne au-dessus de la portée, par exemple pour un solo qui partage une portée avec le chœur.

**Plusieurs couplets.** `<ly2:s>` sous `<ly:s>` est le deuxième couplet, `<ly3:s>` le troisième. Les notes qui portent plusieurs couplets se répètent d’elles-mêmes (section 7). `<lyric-repeat=off>` dans la ligne de réglages désactive cette répétition : tous les couplets restent imprimés et les reprises écrites gardent leur nombre.

**Grilles d’accords.** Dans une mesure qui ne contient que des accords, ceux-ci se partagent la mesure à parts égales : en 4/4, `[C] [G]` place G sur le temps 3. Si la mesure contient une tenue, un silence ou un signe de rythme, les accords suivent le rythme des notes : un accord sans signe vaut une noire, chaque `-` le tient une noire de plus et `0` est un soupir ; `[C] - - [G]` place donc G sur le temps 4. `·` masque un accord à son temps. Une ligne `<ch>` n’est qu’un affichage ; pour entendre des accords, écrivez-les sur une portée.

**Barres de mesure dans les lignes.** Les lignes de paroles, d’accords, de fonctions et de pédale reprennent les barres de mesure de leur musique. `|`, `||`, `|]`, `|:`, `:|`, `:|*3`, `|>` et `>|` y comptent chacune pour une barre, même collées à un mot dans les paroles. Seule la ligne de musique fixe les reprises et les voltas. Pour imprimer une barre dans un mot, mettez le mot entre guillemets droits : `"a|b"`. Une mesure vide dans une ligne de paroles ne saute aucune note : écrivez `*` pour chaque note sans syllabe.

**Fonctions dans une grille.** `<fn> T | D' T |` affiche I, V⁷, I en do majeur. Dans une ligne `<fn>`, `D` est la dominante ; dans une ligne `<ch>`, `D` est l’accord de ré majeur. Une ligne `<fn>` suit le même rythme qu’une ligne d’accords : `<fn> T - - D |` place I sur le temps 1 et V sur le temps 4, et `T_` ou `D__` abrège une fonction comme sur une portée. Les crochets dans une ligne `<fn>` sont des symboles d’accords littéraux ; écrivez les fonctions sans crochets.

**Texte dans la partition.** `<tx> rit. </tx>`, seul sur sa ligne, se place sur la première mesure de la ligne de musique du dessus ; `<tx> <m5> a tempo </tx>` désigne la mesure. À l’intérieur d’une ligne de musique, il marque le temps où il se trouve. Les indications d’effectif comme « Tutti », « Solo », « S solo » ou « Chor » s’impriment en gras, et les indications d’interprétation comme « cresc. », « dim. », « rit. », « poco a poco cresc. » ou « (cresc.) » en italique.

**Pédale.** Une ligne `<pd>` contient un signe par note attaquée : `P` enfonce la pédale de sustain sur cette note (réécrit alors qu’elle est enfoncée, il change la pédale), `*` la relève après cette note et `-` la laisse telle quelle. `|` peut séparer les mesures. Au piano, les deux mains partagent la pédale, imprimée sous forme de crochets Ped. ; sur une portée de guitare, la même ligne laisse vibrer les notes. La lecture, l’export MIDI et la sortie MIDI la suivent (CC64). Elle ne change jamais les notes. À l’orgue, au clavecin et sur les autres claviers sans pédale de sustain, la ligne est conservée, mais masquée et muette.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Données sur plusieurs lignes.** Une ligne de paroles, d’accords ou de pédale fermée par sa propre balise avec une barre oblique peut se répartir sur plusieurs lignes ; elle se lit comme une seule : `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Les balises de portée ne se ferment jamais. Une ligne de tablature se poursuit sans balise de fermeture : une ligne sans balise, juste en dessous, qui commence par un diagramme de tablature continue la même ligne (section 11).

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

| Écrivez | Signification |
| --- | --- |
| `\|: … :\|` | Reprise simple (le passage est joué deux fois) |
| `:\|*3` | Trois passages en tout (de 2 à 16) |
| `\|>` … `:\|` | Première volta (1re fois). La seconde volta (2de fois) suit la barre de reprise ; `>\|` termine une seconde volta plus longue, `>\|\|` avec un crochet fermé. |
| `%` | Répète la mesure précédente ; seul dans sa mesure, aussi dans les lignes de batterie |
| `\|\|` | Double barre |
| `\|]` | Barre finale |
| `<m8><d.c. al fine>` | Renvois à une mesure : `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Section A à partir de la mesure 1. `@[>ABBA]` fixe l’ordre d’exécution. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Reprise des couplets.** Dans chaque voix d’un chant, la reprise automatique va de la première à la dernière mesure où une note porte au moins deux couplets, avec toutes les mesures intermédiaires. Si de tels passages se chevauchent dans plusieurs voix, ils partagent une seule reprise. Le plus grand nombre de couplets sur une même note fixe le nombre de passages, jusqu’à 16. Une reprise écrite a la priorité lorsqu’elle chevauche d’autres mesures. Sur les mêmes mesures, le nombre le plus élevé s’applique, sauf avec une première et une seconde volta, qui gardent le nombre écrit. Ici, la musique est jouée deux fois, une par couplet :

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

Une liaison de prolongation (`~`) sur la première note de la seconde volta prolonge la note écrite avant la première volta, et non la dernière note de la première volta. Ici, les deux voltas tiennent le C de la deuxième mesure :

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Signes d’octave

`<+8>` joue la suite de cette portée une octave plus haut et imprime 8va ; `<-8>` la joue une octave plus bas, avec 8vb. `<+0>` revient au registre normal. Un signe remplace le précédent et ne s’y ajoute jamais ; il n’y a pas de balise de fermeture.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articulation et expression

Une liaison d’expression entoure deux notes ou plus d’astérisques simples. Tous les autres signes sont des préfixes entre accolades, écrits juste avant la note, l’accord ou la fonction qu’ils concernent. Les préfixes se cumulent : `{mf}{st}1`, `{p}*1_2_ 3*`.

| Écrivez | Signification |
| --- | --- |
| `*1_2_ 3*` | Liaison d’expression |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, accent, marcato, point d’orgue |
| `{ppp}` … `{fff}` | Nuances : `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Nuance éditoriale : se joue comme la nuance ordinaire et s’imprime entre parenthèses |
| `3 {br}4` | Respiration après 3 : écrivez-la avant la note qui suit la respiration |
| `3 {cs}4` | Césure après 3, écrite de la même façon |
| `{ap}[531]` | Accord arpégé |
| `{2}1` `{32}1` | Petites notes d’ornement avant la note |
| `*{2}3*` | Liaison de la petite note à sa note principale ; les étoiles n’entourent que ces deux notes |
| `{tr}3` | Trille avec la note supérieure de la gamme ; `{tr#}` / `{trb}` altèrent celle-ci |
| `{mo}` / `{mo/}` | Mordant supérieur / inférieur |
| `{tm}` `{tm/}` `{tm//}` | Trémolo en triples croches, en croches, en doubles croches |
| `{tn}5` / `{tn/}5` | Gruppetto / gruppetto renversé ; `{tn#}` / `{tnb}` altèrent la note supérieure |
| `{cr}1` … `{/cr}4` | Soufflet de crescendo ; `{/cr}` le ferme avant la note où il s’arrête |
| `{dim}1` … `{/dim}4` | Soufflet de diminuendo, fermé de la même façon |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Nuances accentuées sur une seule note ; après `{fp}`, la suite est piano |
| `{fe}0` `{f}0` | Point d’orgue ou nuance sur un silence |
| `{ca}4` / `{(ca)}4` | Altération de précaution, simple ou entre parenthèses ; le son ne change pas |
| `{f0}` … `{f5}` | Numéro de doigt (0 = corde à vide) ; sur un accord, un chiffre par note à partir du bas : `{f1-4}[135]` |
| `{s1}` … `{s6}` | Numéro de corde cerclé ; `{f2}{s3}5` combine les deux |
| `·` `·_` `·'` | Silence invisible : garde le temps d’une voix et n’imprime rien, aussi dans un n-olet : `(1_·_3_)` |

Les accents se jouent plus fort et les notes staccato durent moitié moins. Les cordes, bois et cuivres solistes leur donnent la forme d’un vrai jeu : une note staccato jaillit et retombe aussitôt, un accent attaque avec force puis s’apaise. Un soufflet se termine aussi avant la nuance ou le soufflet suivant de sa partie. Une nuance agit dans sa propre voix ; une voix sans nuances propres suit celles des autres voix de sa portée. `<groove=swing>` ou `<groove=inegal>` change l’interprétation, pas la notation. Le swing retarde chaque note qui commence sur la seconde croche d’un temps, même après une note pointée, une liaison de prolongation ou un silence.

Dans l’affichage cde, un signe complet passe avant une petite note : `{f}g` est un sol forte. La petite note fa s’écrit `{f_}g`.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Autres signes pour clavier.** Ces signes viennent des éditions imprimées pour clavier. Les ornements emploient les notes de la tonalité et tiennent dans la durée de la note écrite.

| Écrivez | Signification (notes d’exemple en do majeur) |
| --- | --- |
| `{mo~}5` | Mordant supérieur long : G A G A G |
| `{mo+}5` | Mordant supérieur qui se termine par le bas : G A G F G |
| `{upprall}5` | Depuis la note inférieure, puis deux fois depuis le haut : F G A G A G |
| `{upmordent}5` | De même, avec une dernière montée depuis le bas : F G A G A G F G |
| `{downprall}5` | Depuis le haut, en passant par la note inférieure : A G F G A G |
| `{downmordent}5` | De même, avec une dernière montée depuis le bas : A G F G A G F G |
| `{prallmordent}5` | Deux fois depuis le haut, puis une fois depuis le bas : A G A G F G |
| `{downprall+}5` | `{downprall}` avec la note inférieure haussée d’un demi-ton : A G F♯ G A G |
| `{prallmordent+}5` | `{prallmordent}` avec les deux notes voisines haussées d’un demi-ton : A♯ G A♯ G F♯ G |
| `{mordentturn}5` | Un mordant inférieur, puis un gruppetto retardé |
| `5 {lateturn+}5~` | Gruppetto sur une note reliée par une liaison de prolongation : la note est tenue pendant le premier tiers, puis vient le gruppetto avec les deux notes voisines haussées d’un demi-ton |
| `{ap+}[531]` | Un seul arpège, de la note la plus grave à la plus aiguë, à travers les deux mains ; à écrire devant l’accord de chaque main |
| `{lowerstaff}58` | Dans `<rh>` : imprime la note sur la portée de la main gauche. La main droite la joue toujours. |
| `:\|{fe}` | Point d’orgue au-dessus et au-dessous de la barre de reprise d’une partie de clavier. Il est seulement imprimé ; aucune note n’est allongée. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Plages.** Une balise de fin après la dernière note étend `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` ou `{fe}` à toutes les notes jusqu’à cette balise : `{st}1 2 3 4{/st}`. Un préfixe sans balise de fin ne concerne toujours qu’une seule note. Les plages peuvent traverser les barres de mesure et se cumuler : `{st}{ac}1 2{/ac} 3{/st}`. Les nuances n’ont pas de plage, car une nuance dure jusqu’à la suivante.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

Les **notes de réplique** sont jouées mais pas chantées, par exemple une introduction écrite sur une portée vocale. `{cu}` … `{/cu}` les imprime en taille normale et `{cu-}` … `{/cu-}` en petit. Elles sont jouées au piano, Chimera ne les chante jamais et les lignes de paroles les sautent : les paroles n’ont donc pas besoin de `*` pour elles. Quand des notes de réplique chevauchent des notes chantées, écrivez-les dans une autre voix (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` et `{cs}` appartiennent à la note précédente de la portée et doivent être suivis d’une note ; ils ne changent pas le rythme. Voici un passage de chœur avec une indication de tempo, une nuance éditoriale, une respiration, une césure et des paroles au-dessus de la portée :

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

## 10. Batterie et percussion

`<d>` est une batterie, `<r>` une portée de percussion à une ligne. Sur `<d>`, chaque instrument correspond à une lettre ; les chiffres de 1 à 9 saisissent les mêmes lettres.

| Touche | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lettre | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Son | grosse caisse | caisse claire | charleston fermé | tom basse | tom médium | tom aigu | crash | ride | charleston ouvert |

Une majuscule ajoute un accent (`S`). `[kx]` fait sonner les deux ensemble, `(k_s_x_)` est un triolet, `{s}s` une frappe d’ornement (fla), `{tm}s` un roulement et `0` un silence. `·` garde un temps muet sans imprimer de silence. `<ly:d>` note le doigté des baguettes, par exemple `R L R L`. Autres frappes : `sb` note fantôme de caisse claire, `s#` cross-stick, `kb` grosse caisse acoustique, `xb` charleston au pied, `r#` cloche de la ride, `c#` splash et `rb` cymbale chinoise.

Sur `<r>`, les chiffres sont des instruments de percussion. `b` ou `#` après le chiffre donne un autre son :

| Chiffre | seul | avec `b` | avec `#` |
| --- | --- | --- | --- |
| `1` | maracas | cabasa | vibraslap |
| `2` | cloche à vache | agogô grave | agogô aigu |
| `3` | triangle ouvert | triangle étouffé | conga grave |
| `4` | bongo aigu | bongo grave | conga aiguë ouverte |
| `5` | güiro court | conga aiguë étouffée | güiro long |
| `6` | wood-block aigu | wood-block grave | timbale aiguë |
| `7` | claquement de mains | sifflet court | sifflet long |
| `8` | claves | cuíca étouffée | timbale grave |
| `9` | tambourin | tambourin étouffé | cuíca ouverte |

Les lettres de la batterie s’emploient aussi sur `<r>`, où `t` est un tambourin. Sur `<d>`, un instrument de percussion s’écrit par son nom entre accolades, par exemple `{claves}`, `{hi-bongo}` ou `{hand-clap}`.

**Signes d’expression.** Les deux lignes acceptent `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` ainsi que les nuances, soufflets et plages de la section 9 : `{mf}c--- | {f}c--- |` ou `{st}1 2{/st} {ac}8 {fe}0 |`. Un accent rend le même son plus fort. Les liaisons d’expression et les ornements de hauteur comme `{tr}` n’ont pas leur place ici.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tablature de guitare

Une ligne de tablature donne les cordes et les cases exactes. Un diagramme entre accolades énumère les cordes de la plus grave (corde 6) à la plus aiguë (corde 1) ; `-` laisse une corde muette, `x` est une attaque étouffée. Les cases 0 à 11 s’écrivent `0123456789AB` ; un point au-dessus ajoute 12.

Tapez `_` ou `__` après le diagramme. Script place une ou deux lignes sous chaque case jouée et sous chaque `x` étouffé. Par exemple, `{-3----}_` devient `{-3̲----}` et `{0--23-}__` devient `{0̳--2̳3̳-}`. Pour une croche pointée, tapez `_'`. L’apostrophe s’écrit une seule fois, après l’accolade fermante, comme dans `{-3̲----}'` ou `{-3̲2̲0̲1̲0̲}'`. Une noire pointée s’écrit `{x32010}'`. Le `-` qui prolonge la durée vient en dernier, comme dans `{x32010}'-`.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` et `<capo=2>` règlent l’instrument avant la tablature. Dans l’affichage cde, les mêmes cases s’écrivent avec des lettres (`{-dcaba}`). La grammaire complète de la tablature, y compris pour les luths et les chœurs (cordes doubles), se trouve dans l’aide-mémoire de tablature de l’éditeur.

Une ligne de tablature peut se poursuivre : une ligne placée juste en dessous et commençant par un diagramme continue la même ligne sans nouvelle balise. Une accolade courte comme `{ff}` ou `{2}` au début d’une ligne est un préfixe d’expression ou d’ornement, pas un diagramme.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Deux points au-dessus ajoutent 24. Un chiffre avant un diagramme fixe cette note sur ces cordes : `<tb:g1> 1{----1-} 3{----5-} |`.

Sur une portée de guitare, les numéros de doigt et de corde (section 9) guident la tablature automatique : `{f0}` demande une corde à vide, `{f1}`–`{f4}` une note appuyée sur une case et `{sN}` la corde N. Les positions écrites dans une tablature ne sont pas déplacées.

<a id="12-document-options"></a>

## 12. Options du document

| Balise | Effet |
| --- | --- |
| `<voicing=full>` | Smart voicing (voicing intelligent) : les fonctions choisissent une conduite des voix fluide sur toute la phrase. Les notes supérieures et les basses écrites restent fixes. |
| `<voicing=off>` | Par défaut : chaque fonction utilise sa disposition serrée sous sa note supérieure. Si quatre voix ne peuvent pas contenir toutes les notes, la quinte juste est omise en premier, puis la fondamentale d’un accord de septième. La tierce et la septième restent, et un message signale la note manquante. |
| `<fifth=omit>` / `<fifth=keep>` | Smart voicing peut omettre la quinte juste / la garde |
| `<doubling=omit>` / `<doubling=allow>` | Pas de note doublée dans les voix intérieures, à aucune octave / doublures permises |
| `<third=omit>` | Disposition en power chord |
| `<temperament=just>` | Tempérament de lecture : `equal` (par défaut), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 en Hz, de 380 à 480 (440 par défaut) |

Sans les balises de quinte, de doublure et de tierce, le mode Full garde des accords complets. Dès que vous en écrivez une, écrivez à la fois `fifth` et `doubling` pour que le résultat soit explicite.

<a id="13-typed-and-displayed-forms"></a>

## 13. Formes saisies et formes affichées

L’éditeur affiche certains signes sous forme de symboles combinés. Les deux écritures ont le même sens, et les fichiers peuvent utiliser l’une ou l’autre.

| Saisie | Affichage |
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

Une altération est enregistrée sous la forme d’un seul trait combiné, à la place de l’altération, quel que soit l’ordre de saisie : `4#9`, `49#` et `4̇#` deviennent tous `4̸̇` ; `3b9` devient `3̶̇`. Pour chercher les dièses ou les bémols dans un fichier enregistré, cherchez ce trait (U+0338 pour le dièse, U+0336 pour le bémol). Un texte collé sous forme Unicode composée, comme `ḃ` ou `ḅ`, se lit comme `b` avec le point d’octave combiné.

<a id="14-writing-a-correct-script"></a>

## 14. Écrire un script correct

Cette section réunit les erreurs les plus fréquentes, chez les personnes comme chez les assistants IA, avec la règle qui évite chacune d’elles.

### Dans quelle octave se trouve un chiffre

Les chiffres seuls `1`–`7` se trouvent dans une même octave. Elle commence sur la tonique, située au do central (C4) ou plus haut, mais en dessous de C5. `8` et `9` après un chiffre le descendent ou le montent d’une octave ; ce ne sont jamais des degrés.

| Tonalité | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| do majeur (C) | C4 | G4 | B4 | C3 | G3 | C2 |
| sol majeur (G) | G4 | D5 | F♯5 | G3 | D4 | G2 |
| fa majeur (F) | F4 | C5 | E5 | F3 | C4 | F2 |
| la mineur (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Aucune portée ne change le registre à votre place : `1` sur `<b>` ou `<lh>` est la même hauteur que `1` sur `<s>`. Écrivez la basse et la main gauche avec `8` ou `88`. Tessitures habituelles, en chiffres de do majeur : soprano `1`–`59` (C4–G5), alto `58`–`29` (G3–D5), ténor `18`–`5` (C3–G4), basse `388`–`1` (E2–C4) ; main gauche du piano environ `188`–`1` (C2–C4). Les symboles d’accords écrits sur une portée (`[C]`, `[Am]`) sonnent autour du do central sur toutes les portées ; une main gauche ou une basse s’écrit donc en chiffres.

### Compter une mesure

Comptez chaque mesure en noires. Le total doit correspondre au chiffrage de mesure : 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Seule la levée `<m0>` est plus courte.

| Mesure à 4/4 | Compte | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | correct |
| `3- 2 1-` | 2 + 1 + 2 = 5 | un temps de trop |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | correct |

À 6/8, un temps est une noire pointée : `1' 2'`, `1_2_3_ 4_5_6_` et `1--` sont des mesures complètes.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Des paroles qui tombent juste

Dans chaque mesure, le nombre de syllabes, de `_` et de `*` doit être égal au nombre de notes de cette mesure ; les silences et la seconde note d’une liaison de prolongation ne prennent pas de syllabe. Gardez dans la ligne de paroles les barres de mesure de la musique. En coréen, en japonais et en chinois, écrivez un caractère par note, séparés par des espaces.

### Première et seconde volta

`|>` marque seulement le début de la première volta, qui se termine par `:|`. La seconde volta commence juste après cette barre de reprise et n’a pas de signe d’ouverture : `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Seule une seconde volta de plus d’une mesure demande `>|` (ou `>||`) à la fin. Une liaison de prolongation au début de la seconde volta (`~` sur sa première note) prolonge la note placée avant `|>`.

### Guitare

Une ligne de tablature est la partie de guitare complète : elle imprime la notation et la tablature, et elle sonne. N’écrivez pas les mêmes accords une seconde fois dans une ligne de portée `<g>`, sinon la guitare les joue deux fois. Dans un diagramme, `-` est une corde qui n’est pas jouée et `x` une frappe étouffée et percussive : un accord de D en cordes à vide est `{--0232}`, et non `{xx0232}`.

### Petite liste de contrôle

1. Une ligne de réglages avec tempo, chiffrage de mesure et tonalité ; les tonalités mineures se terminent par `m`.
2. Chaque ligne de musique commence par sa balise de portée ; `<p>`, `<guitar>` et `<drum>` sont seuls sur leur ligne.
3. Chaque mesure de chaque portée correspond au chiffrage de mesure, et toutes les portées d’un système ont le même nombre de mesures.
4. La basse et la main gauche utilisent `8` ou `88` ; les voix gardent leur ordre et leur tessiture.
5. Dans les tonalités mineures, `3b`, `6b` et `7b` pour le mineur naturel ; `7` seulement pour la sensible.
6. Les paroles correspondent aux notes, mesure par mesure.

---

Grammaire de TonalScript © 2026 le projet TonalScript. Ce document est placé sous licence [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Vous pouvez le partager et l’adapter, y compris à des fins commerciales, à condition d’en citer la source. Cette licence ne couvre pas les noms « TonalScript » et « TonalPad ».
