# Gramática de TonalScript

[Original en inglés](GRAMMAR.md)

TonalScript escribe música en texto plano: melodía, ritmo, armonía, letra, cifrado de acordes, tablatura de guitarra y batería. Un archivo de TonalScript se puede leer en cualquier editor de texto, lo puedes escribir a mano o pedírselo a un asistente de IA, y se abre en el [editor de TonalScript](https://app.tonalscript.com/?lang=es) como partitura y como sonido.

Esta es la gramática actual, la de TonalScript 0.25.19 (diciembre de 2026), y la única: una forma que no está descrita aquí no es TonalScript. Todos los ejemplos completos que aparecen en un bloque `tonalscript` se han comprobado con el motor de TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Contenido: [Documento](#1-document) · [Altura](#2-pitch) · [Ritmo](#3-rhythm) · [Acordes y armonía](#4-chords-and-harmony) · [Pentagramas](#5-staves-and-layers) · [Letra, acordes y texto](#6-lyrics-chord-charts-and-score-text) · [Forma](#7-form-and-repeats) · [Signos de octava](#8-octave-signs) · [Expresión](#9-articulation-and-expression) · [Batería](#10-drums-and-percussion) · [Tablatura de guitarra](#11-guitar-tab) · [Opciones](#12-document-options) · [Formas en pantalla](#13-typed-and-displayed-forms) · [Cómo escribir un script correcto](#14-writing-a-correct-script)

<a id="1-document"></a>

## 1. Documento

Un documento es una serie de líneas. Las etiquetas se escriben entre paréntesis angulares: `<tempo=84>`, `<s>`, `<ly>`.

| Línea | Significado |
| --- | --- |
| `# Title` | Título. `## Subtitle` (subtítulo), `### Composer` (compositor), `#### Lyricist` (letrista), `##### Arranger` (arreglista) y `###### Copyright` funcionan igual: escribe solo el nombre, un nivel por línea. Cuenta la primera línea de cada nivel. |
| `<tempo=84> <4/4> <1=C>` | Ajustes: tempo en negras, compás y tonalidad. |
| `<m1>` | Empieza el compás 1 y un nuevo sistema de la partitura. `<m2>`, `<m3>` … empiezan compases posteriores. |
| `<s> 1 2 3 5 \|` | Una línea de música: la etiqueta del pentagrama y después las notas. |
| cualquier otra línea de palabras | Texto normal. Nunca suena ni aparece en la partitura. |

Una línea de notas sin etiqueta continúa el pentagrama de la línea que tiene justo encima. Después de una línea en blanco o de una línea de palabras es texto normal, igual que las notas escritas tras una etiqueta que va sola, como `<drum>`. Esa línea no suena y el editor la señala en un aviso. Empieza cada línea de música con la etiqueta de su pentagrama y no mezcles notas con párrafos de texto.

### Ajustes

- **Tempo** `<tempo=84>`: negras por minuto, 30–240. La indicación de tempo en palabras puede ir antes del número o sola: `<tempo=Allegro 120>` muestra *Allegro* en negrita con ♩ = 120, y `<tempo=Andante mosso>` muestra las palabras y mantiene el tempo que ya estaba en marcha (60 si está al principio de la pieza). Las palabras empiezan por una letra; un número al final siempre es el tempo, así que escribe «Tempo I», no «Tempo 1».
- **Compás** `<3/4>`, `<6/8>`: numerador de 1 a 16, denominador 2, 4, 8 o 16. `<4/4=C>` muestra el compasillo con el signo C y `<2/2=C/>` muestra el compás partido (alla breve) con ¢; el signo solo cambia lo que se imprime.
- **Tonalidad** `<1=C>`, `<1=F#>`, `<1=Bb>`; las tonalidades menores terminan en `m`: `<1=Am>`, `<1=C#m>`.

Un ajuste escrito después de una etiqueta de compás cambia a partir de ese compás, en todos los pentagramas: `<m5><tempo=90><3/4><1=G>`. Si hay una línea en blanco antes y la línea de un pentagrama justo debajo, esa línea de ajustes también empieza el pasaje en ese compás, como una línea que solo contiene `<m5>`: una voz o una letra que aparece ahí por primera vez, como `<s.2>`, empieza en el compás 5. Entre las líneas de un mismo pasaje solo cambia el ajuste.

### Anacrusa

`<m0>` es un compás de anacrusa con su duración real. Después viene `<m1>`. La línea de batería empieza en `<m1>` o escribe la anacrusa como un silencio de la misma duración, por ejemplo `<d> 0_ | x x x x |`. No se admiten golpes de batería en la anacrusa.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Saltos de página

`<page>` empieza una página nueva en el primer compás escrito después. Ponlo solo en una línea, encima del `<mN>` de ese compás, o dentro de una línea de música, antes del compás. Solo determina la página en Paper View, al imprimir y en el PDF: las notas, las duraciones, los números de compás y la reproducción no cambian. Una página nueva siempre empieza también una línea nueva. Un `<page>` antes del primer compás o después del último no hace nada.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Varias canciones en un script

Un `# Title` escrito debajo de la música empieza otra canción cuando la música vuelve a empezar: las líneas que siguen al título fijan un compás, un tempo o una tonalidad, o bien un pentagrama que ya tiene música se escribe otra vez sin número de compás o desde un compás anterior.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

La canción anterior termina con una barra final. La canción nueva empieza en una línea nueva con sus propios nombres `#`–`#####` y vuelve a mostrar su tonalidad, su compás y su tempo; la línea de copyright `######` pertenece al script entero. Escribe `<page>` encima del título si quieres una página nueva. Un `<mN>` nombra un compás del script entero, así que la numeración continúa: el editor escribe `<mN>` debajo del segundo título y vuelve a numerar esa canción cuando la música de arriba se alarga o se acorta; en la partitura impresa, cada canción se cuenta otra vez desde 1. La tonalidad, el compás y el tempo se mantienen hasta que la canción nueva escribe los suyos. Las repeticiones, D.C. y D.S., y los matices dinámicos nunca pasan a otra canción. Todas las canciones comparten los pentagramas del script.

Una línea que empieza por `# ` siempre es un nombre, nunca un comentario. Escribe los comentarios como líneas de palabras normales, sin `#`.

<a id="2-pitch"></a>

## 2. Altura

### Números: grados de la tonalidad

`1`–`7` son los grados de la escala mayor sobre la tónica de la tonalidad y `0` es un silencio. En Do mayor (C), `1` es C4 (do central).

| Escribe | Significado |
| --- | --- |
| `1 2 3 4 5 6 7` | En Do mayor: C D E F G A B (do re mi fa sol la si) |
| `19` / `18` | Una octava arriba / abajo. `199` son dos octavas arriba. Cada marca adicional mueve una octava más: `1888` son tres octavas abajo. Las marcas opuestas se anulan: `198` = `1`. |
| `4#` / `7b` | Un semitono arriba / abajo. También valen `##` y `bb`. |
| `0` | Silencio |

El mismo número significa la misma altura en todas partes: en una melodía, como nota superior de un acorde o como su bajo.

**Las tonalidades menores se escriben tal cual.** Los números siguen siendo los grados de la escala mayor que tiene la misma tónica, así que la escala menor natural se escribe `1 2 3b 4 5 6b 7b`. En La menor, un `3` sin alteración es C♯ y `3b` es C. No se baja ningún grado automáticamente.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Letras: nombres de las notas

El editor puede mostrar y editar la misma música con nombres de notas en lugar de números (vista **cde**). Las letras minúsculas se escriben a la manera alemana, `c d e f g a h`: `h` es B (si) y `hb` es B♭ (si bemol). El cifrado con mayúsculas sigue siendo internacional: `[B]` es Si mayor y `[Bb]` es Si♭ mayor. Las letras sin alteración siguen la armadura: en La mayor (A), `a h c d e f g` es A B C♯ D E F♯ G♯. Escribe `♮` para un becuadro, y `#` y `b` para un sostenido o un bemol absolutos. Las marcas de octava `9`/`8` y todas las marcas de ritmo funcionan igual que con los números.

Los archivos de TonalScript se guardan en números; el editor traduce entre las dos vistas, y cambiar de vista nunca cambia la música. Elige en pantalla la que leas con más facilidad, pero escribe en números los archivos y las respuestas de una IA: un archivo de texto escrito con letras no suena (una `d` suelta se leería incluso como el acorde d). La excepción son los trastes con letras de la tablatura, como `{-dcaba}`, que se leen igual en un archivo.

<a id="3-rhythm"></a>

## 3. Ritmo

Una nota sin marcas es una negra. Las marcas van después de la altura.

| Escribe | Significado |
| --- | --- |
| `1` | Negra |
| `1_` `1__` `1___` | Corchea, semicorchea, fusa. Cada `_` reduce el valor a la mitad. |
| `1'` | Puntillo: `1'` es una negra con puntillo y `1_'` una corchea con puntillo. |
| `1-` `1--` `1---` | Cada `-` añade una negra: blanca, blanca con puntillo, redonda. |
| `1_ 1_~` | Ligadura de prolongación: `~` va en la segunda nota, que repite la misma altura. |
| `(1_2_3_)` | Tresillo: tres notas iguales en el tiempo de dos. |
| `(!1_2_3_)` | El mismo tresillo, impreso sin corchete ni número. `!` sirve para todos los grupos irregulares. |
| `0` `0_` `0-` | Los silencios llevan las mismas marcas. |
| `\|` | Barra de compás. `\|\|` es una doble barra. |

Las notas breves escritas juntas se unen con una misma barra de corcheas: `1_2_3_4_`. Un espacio empieza un grupo nuevo: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Acordes y armonía

### Notas simultáneas

Las notas entre corchetes suenan a la vez y se escriben de arriba abajo o en cualquier orden: `[531]` es G E C en Do mayor. Las marcas de ritmo van después del corchete: `[531]-` es una blanca.

### Cifrado de acordes en un pentagrama

Una letra mayúscula después de `[` es el cifrado de un acorde que suena: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Usa el cifrado internacional (B es si natural, Bb es B♭, si bemol). Las letras minúsculas entre corchetes solo son notas en la vista cde del editor; en un archivo, escríbelas como números (`[531]`). Un acorde mayor con sexta añadida se escribe como el acorde menor con séptima sobre el mismo bajo, `[Am7/C]`, y no `[C6]`. Se aceptan las grafías habituales, como `CM7`, `C^7`, `Cmin7`, `Cø7` y `C°7`.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funciones armónicas

Una función nombra un acorde por su papel en la tonalidad. La mayúscula indica un acorde mayor y la minúscula, uno menor. Las letras siguen la teoría funcional alemana.

| Escribe | En Do mayor (C) |
| --- | --- |
| `T` `S` `D` | Tónica C, subdominante F, dominante G (mayores) |
| `t` `s` `d` | Do menor, Fa menor, Sol menor |
| `DD` / `SS` | Dominante de la dominante (Re mayor) / subdominante de la subdominante (Si♭ mayor) |
| `Tp` `Sp` `Dp` | Acordes relativos (*Parallelklang*) menores: La menor, Re menor, Mi menor |
| `TP` | La mayor |
| `Tg` `Dg` | Acordes contrarrelativos (*Gegenklang*): Mi menor, Si menor |
| `N` / `n` | Un semitono por encima: Re♭ mayor / Re♭ menor |
| `Dv` | Disminuido: B D F |
| `Dvv` | Séptima disminuida: B D F A♭. `DV` es el mismo acorde. |

Así mueve el acorde cada letra que sigue a la primera:

| Letra | Desde un acorde mayor | Desde un acorde menor |
| --- | --- | --- |
| `p` / `P` | la fundamental baja una tercera menor | la fundamental sube una tercera menor |
| `g` / `G` | la fundamental sube una tercera mayor | la fundamental baja una tercera mayor |
| `N` / `n` | la fundamental sube un semitono | la fundamental sube un semitono |
| `v` | la fundamental sube una tercera mayor, acorde disminuido | misma fundamental, acorde disminuido |
| `v` después de `v` | añade la séptima disminuida | |

Una letra de relación mayúscula da un acorde mayor; una minúscula, un acorde menor. Reglas:

- Una función tiene como máximo tres letras, sin contar `v`.
- Solo `DD` y `SS` repiten una letra. Otra `T`, `S` o `D` empieza un acorde nuevo: `TSD` son tres acordes, `T S D`.
- Las letras de relación no se repiten: `Tpp` no es un acorde.
- El ritmo va después de las letras: `T_` es un acorde de corchea y `T_S_D_`, tres acordes de corchea.

**Color y séptimas**, escritos después de las letras de la función:

| Escribe | Acorde sobre C |
| --- | --- |
| `T'` / `T"` | Acorde de séptima C E G B♭ (C7) / de séptima mayor C E G B (Cmaj7) |
| `T~` | Cuarta suspendida C F G |
| `T9` | Segunda suspendida C D G |
| `T99` | Aumentado C E G♯ |
| `T8` / `T88` | Disposición drop 2 / drop 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–función–bajo (SFB)

Un número antes de la función es la **nota superior**; el acorde se construye por debajo de ella. Un número después de la función es el **bajo**. Un signo de inversión al final elige la inversión en lugar de escribir el bajo.

| Escribe | Resultado en Do mayor |
| --- | --- |
| `5T` | Do mayor con G arriba: G E C |
| `19T` | C5 arriba: C5 G4 E4 |
| `5T1.` | G arriba, C4 escrito en el bajo |
| `19T18.` | C5 G4 E4 sobre C3 |
| `T.` `T,` `T:` `T;` | Bajo en la fundamental, la tercera, la quinta, la séptima |
| `T/` `T\` | Bajo en la segunda, la cuarta |

Un signo de inversión coloca el bajo en el registro más cercano por debajo del acorde. Un acorde tiene como máximo cuatro notas que suenan.

Una nota superior que no pertenece a la tríada la completa: `4T` es una cuarta suspendida (C F G), `7T` añade la séptima mayor, `6T` toca el acorde sobre el 6 (La menor, escrito `6Tp`) y `2T` conserva la tercera y añade la novena (C E G D). Las marcas explícitas tienen prioridad: `2T9` es una segunda suspendida.

La armonía dura lo mismo que la primera nota superior; si no la hay, lo mismo que la primera nota del bajo; y si tampoco la hay, sigue el ritmo de la propia función (una negra si no lleva marcas).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Pentagramas y capas

| Etiqueta | Pentagrama |
| --- | --- |
| `<1>` `<2>` `<3>` | Pentagramas generales en clave de sol, por orden numérico |
| `<s>` `<a>` `<t>` `<b>` | Soprano, contralto, tenor (clave de sol con 8vb), bajo |
| `<p>` y después `<rh>` y `<lh>` | Sistema de piano con mano derecha y mano izquierda |
| `<g>` | Pentagrama de guitarra con tablatura |
| `<d>` / `<r>` | Batería / percusión en una sola línea |

Un número después de la letra nombra otro pentagrama del mismo tipo (`<s2>`, `<rh2>`). Un punto añade una capa (voz) independiente en el mismo pentagrama: `<s.2>`, `<rh.2>`. Las etiquetas de instrumento, solas en una línea, eligen el sonido: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` y otras. En un pentagrama `<g>`, el instrumento fija también el nombre, la clave, la afinación y el estilo de la tablatura: `<g> <lute>` muestra letras francesas, `<g> <theorbo>` cifras italianas, y un instrumento melódico como `<g> <cello>` no lleva tablatura.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Las dos manos

Las dos manos de un instrumento de teclado (`<rh>` y `<lh>`) se emparejan solas. Es igual en todos los instrumentos que se tocan a dos manos: piano, piano eléctrico, órgano, clavecín y los demás. Escribe notas en una mano y funciones solas en la otra. Una función sola es la que no lleva escrita ni nota superior ni bajo.

Una función en la mano izquierda se coloca debajo de la nota de la mano derecha. La mano izquierda toca un acorde que cabe en una mano: el bajo en el registro grave (aproximadamente E2–D3) y dos notas interiores justo por encima, todas por debajo de la nota de la mano derecha.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Aquí la mano izquierda toca G2 D3 G3 debajo de B4, C3 E3 G3 debajo de A4, D3 F♯3 A3 debajo de G4, y G2 D3 B3 debajo de F♯4, que es una nota de paso: el acorde sigue siendo una simple tónica.

Una función en la mano derecha se coloca encima de la nota de la mano izquierda. Esa nota del bajo decide la inversión (fundamental, tercera, quinta o séptima; con cualquier otra nota, el acorde queda en estado fundamental), la mano derecha toca tres voces superiores en posición cerrada a partir de F3 y solo la mano izquierda toca el bajo.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Aquí la segunda `T` cae sobre E3 y se convierte en `T,`. Una `D` sobre la séptima (F debajo de G) se lee V⁴₂.

- Debajo de una nota superior, una función sin signo de inversión está en estado fundamental; un signo de inversión o un número de bajo escrito siguen decidiendo el bajo. Una nota superior que no es nota del acorde (una nota de paso) solo fija el registro.
- Donde la otra mano tiene un silencio, el acorde se queda en el registro grave y toca él mismo todas las notas del acorde.
- Las capas se emparejan por número (`<rh.2>` con `<lh.2>`); si la otra mano no tiene una capa con ese número, se usa su primera capa. Donde las dos manos escriben funciones, no se empareja nada.
- Las notas superiores escritas, los bajos escritos, los signos de inversión y los acordes entre corchetes se quedan exactamente como están.

El voicing inteligente (Smart voicing, `<voicing=full>`) sigue eligiendo entre las disposiciones posibles sobre un bajo. Con el voicing inteligente y `<doubling=omit>`, las voces superiores no repiten la nota del bajo en ninguna octava, así que nunca se mueven en octavas con él: una tríada conserva sus otras dos notas (la tercera y la quinta, si el bajo es la fundamental). Además, `<fifth=omit>` quita la quinta solo donde quedan dos notas superiores, como en un acorde de séptima (tercera y séptima).

El cifrado del análisis sigue la misma regla en todas partes: cuando el bajo de otro pentagrama es la séptima de un acorde escrito, el análisis lee el acorde de séptima. Esto también vale cuando el voicing inteligente omite la quinta del acorde.

### Otros pentagramas: `bass=` y `top=`

Los pentagramas que no son las dos manos de un mismo instrumento nunca se emparejan solos: las voces de un coro, los pentagramas numerados, las capas de guitarra. En ellos, nombra en la etiqueta la capa que se debe seguir. `bass=` coloca cada función sola encima de la nota que suena en la capa nombrada, como la mano derecha sobre la izquierda; `top=` la coloca debajo de la nota que suena en la capa nombrada, como la mano izquierda bajo la derecha.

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

Escribe el atributo una sola vez; las líneas siguientes de esa capa usan la etiqueta simple. Una capa lleva `bass=` o `top=`, nunca los dos. Entre dos manos, el atributo solo hace falta para un emparejamiento distinto del automático.

Cada pentagrama tiene su propia línea de tiempo. Las etiquetas de compás alinean los pentagramas: escribe `<m2>` antes del segundo compás de cada pentagrama, o pon una línea solo con `<m2>` antes de los pentagramas de ese sistema.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Letra, cifrado de acordes y texto en la partitura

Las filas de datos van después del pentagrama al que pertenecen. Lo que sigue a `:` nombra el pentagrama de forma explícita.

| Fila | Significado |
| --- | --- |
| `<ly> …` | Letra, una sílaba por nota. `<ly:s>` es la letra de la soprano y `<ly2:s>`, la segunda estrofa. `<ly^:s>` escribe la fila encima del pentagrama. |
| `<ch> …` | Cifrado de acordes encima del pentagrama. No suena. |
| `<fn> …` | Funciones mostradas como números romanos debajo del último pentagrama. No suena. |
| `<tx> … </tx>` | Texto en la partitura, en una sola línea. |
| `<pd> …` | Pedal de resonancia (piano) o dejar sonar (guitarra), una marca por nota. Solo datos, sin sonido propio. |
| `<tb:g1> …` | Tablatura de guitarra para el pentagrama `g1` (sección 11). |

**Letra.** Separa las sílabas con espacios y conserva las barras de compás de la música. Un guion al final une las sílabas de una palabra (`Morn- ing`), `_` prolonga la sílaba anterior sobre la nota siguiente y `*` salta una nota. Un `^` después de la estrofa (`<ly^:s>`, `<ly2^:s.2>`) escribe esa fila encima del pentagrama, como en un solo que comparte pentagrama con el coro.

**Más estrofas.** `<ly2:s>` debajo de `<ly:s>` es la segunda estrofa y `<ly3:s>`, la tercera. Las notas con más de una estrofa se repiten solas (sección 7). `<lyric-repeat=off>` en la línea de ajustes lo desactiva: todas las estrofas se siguen imprimiendo y las repeticiones escritas conservan su número.

**Cifrado.** En un compás que solo contiene acordes, los acordes se reparten el compás por igual: en 4/4, `[C] [G]` pone G en el tiempo 3. Si en el compás hay una prolongación, un silencio o una marca de ritmo, los acordes siguen el ritmo de las notas: un acorde sin marca es una negra, cada `-` lo alarga una negra más y `0` es un silencio de negra, así que `[C] - - [G]` pone G en el tiempo 4. `·` oculta un acorde en su tiempo. Una fila `<ch>` es solo una indicación escrita; para oír los acordes, escríbelos en un pentagrama.

**Barras de compás en las filas.** Las filas de letra, acordes, funciones y pedal repiten las barras de compás de su música. `|`, `||`, `|]`, `|:`, `:|`, `:|*3`, `|>` y `>|` cuentan ahí como una sola barra cada una, en la letra incluso pegadas a una palabra. Solo la línea de música fija las repeticiones y las casillas. Para imprimir una barra dentro de una palabra, ponla entre comillas: `"a|b"`. Un compás vacío en una fila de letra no salta ninguna nota: escribe `*` por cada nota sin sílaba.

**Funciones como cifrado.** `<fn> T | D' T |` muestra I, V⁷, I en Do mayor. En una fila `<fn>`, `D` es la dominante; en una fila `<ch>`, `D` es el acorde de Re mayor. Una fila `<fn>` sigue el mismo ritmo que una fila de acordes: `<fn> T - - D |` pone I en el tiempo 1 y V en el tiempo 4, y `T_` o `D__` acortan una función igual que en un pentagrama. Los corchetes en una fila `<fn>` son cifrados literales; escribe las funciones sin corchetes.

**Texto en la partitura.** `<tx> rit. </tx>` solo en una línea va en el primer compás de la línea de música de arriba; `<tx> <m5> a tempo </tx>` nombra el compás. Dentro de una línea de música marca ese tiempo. Las entradas de conjunto, como «Tutti», «Solo», «S solo» o «Chor», aparecen en negrita, y las indicaciones de interpretación, como «cresc.», «dim.», «rit.», «poco a poco cresc.» o «(cresc.)», en cursiva.

**Pedal.** Una fila `<pd>` lleva una marca por cada ataque de nota: `P` pisa el pedal de resonancia en esa nota (si ya está pisado, lo cambia), `*` lo suelta después de esa nota y `-` lo deja como está. `|` puede separar los compases. En el piano, las dos manos comparten el pedal, que aparece como corchetes Ped.; en un pentagrama de guitarra, la misma fila deja sonar las notas. La reproducción, la exportación a MIDI y la salida MIDI lo tienen en cuenta (CC64). Nunca cambia las notas. En el órgano, el clavecín y otros teclados sin pedal de resonancia, la fila se conserva, pero queda oculta y sin efecto.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Filas de varias líneas.** Una fila de letra, de acordes o de pedal que se cierra con su propia etiqueta y una barra inclinada puede ocupar varias líneas y se lee como una sola: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Las etiquetas de pentagrama nunca se cierran. Una fila de tablatura continúa sin etiqueta de cierre: una línea sin etiqueta justo debajo que empieza con una posición de tablatura continúa la misma fila (sección 11).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Forma y repeticiones

| Escribe | Significado |
| --- | --- |
| `\|: … :\|` | Repetir una vez (se toca dos veces) |
| `:\|*3` | Se toca tres veces en total (2–16) |
| `\|>` … `:\|` | Primera casilla. La segunda casilla va después del signo de repetición; `>\|` cierra una segunda casilla más larga y `>\|\|` la cierra con el corchete cerrado. |
| `%` | Repetir el compás anterior; va solo en su compás, también en las filas de batería |
| `\|\|` | Doble barra |
| `\|]` | Barra final |
| `<m8><d.c. al fine>` | Saltos en un compás: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Sección A desde el compás 1. `@[>ABBA]` fija el orden de reproducción. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Repetición por estrofas.** En cada voz de una canción, la repetición automática va del primer al último compás en que una nota lleva dos o más estrofas, con todos los compases intermedios. Si esos pasajes se solapan en voces distintas, comparten una sola repetición. El mayor número de estrofas en una misma nota fija cuántas veces se toca, hasta 16. Una repetición escrita tiene prioridad cuando se solapa con otro grupo de compases. Si los compases son los mismos, vale el número mayor, salvo con primera y segunda casilla, que conservan el número escrito. Aquí la música suena dos veces, una por estrofa:

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

Una ligadura de prolongación (`~`) en la primera nota de la segunda casilla continúa la nota escrita antes de la primera casilla, no la última nota de la primera casilla. Aquí las dos casillas mantienen el C del segundo compás:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Signos de octava

`<+8>` toca la música siguiente de ese pentagrama una octava más alta y dibuja 8va; `<-8>`, una octava más baja con 8vb. `<+0>` vuelve al registro normal. Cada signo sustituye al anterior y nunca se suman; no tienen etiqueta de cierre.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articulación y expresión

Una ligadura de expresión encierra dos o más notas entre asteriscos simples. Todas las demás marcas son prefijos entre llaves que se escriben justo antes de la nota, el acorde o la función a la que se aplican. Los prefijos se pueden acumular: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Escribe | Significado |
| --- | --- |
| `*1_2_ 3*` | Ligadura de expresión |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, acento, marcato, calderón |
| `{ppp}` … `{fff}` | Matices dinámicos: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Matiz editorial: suena igual que el normal y se imprime entre paréntesis |
| `3 {br}4` | Respiración después del 3: escríbela antes de la nota que sigue a la respiración |
| `3 {cs}4` | Cesura después del 3, escrita de la misma manera |
| `{ap}[531]` | Acorde arpegiado |
| `{2}1` `{32}1` | Notas de adorno antes de la nota |
| `*{2}3*` | Ligadura de la nota de adorno a su nota principal; los asteriscos encierran solo este par |
| `{tr}3` | Trino con la nota superior de la escala; `{tr#}` / `{trb}` la alteran |
| `{mo}` / `{mo/}` | Mordente superior / inferior |
| `{tm}` `{tm/}` `{tm//}` | Trémolo en fusas, corcheas, semicorcheas |
| `{tn}5` / `{tn/}5` | Grupeto / grupeto invertido; `{tn#}` / `{tnb}` alteran la nota superior |
| `{cr}1` … `{/cr}4` | Regulador de crescendo; `{/cr}` lo cierra antes de la nota en la que termina |
| `{dim}1` … `{/dim}4` | Regulador de diminuendo, cerrado de la misma manera |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Acentos dinámicos en una sola nota; después de `{fp}` se continúa en piano |
| `{fe}0` `{f}0` | Calderón o matiz dinámico sobre un silencio |
| `{ca}4` / `{(ca)}4` | Alteración de cortesía, sola o entre paréntesis; el sonido no cambia |
| `{f0}` … `{f5}` | Número de dedo (0 = cuerda al aire); en un acorde, un dígito por nota desde la más grave: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Número de cuerda en un círculo; `{f2}{s3}5` combina los dos |
| `·` `·_` `·'` | Silencio invisible: ocupa su tiempo en la capa y no imprime nada, también dentro de un grupo irregular: `(1_·_3_)` |

Las notas acentuadas suenan más fuerte y las notas en staccato duran la mitad. Las cuerdas, maderas y metales solistas dan forma a ambas como un intérprete: el staccato salta y se apaga enseguida, y el acento empieza con fuerza y se asienta. Un regulador también termina antes del siguiente matiz o regulador de su parte. Un matiz se aplica a su propia voz; una voz sin matices propios sigue los de las otras voces de su pentagrama. `<groove=swing>` o `<groove=inegal>` cambia la interpretación, no la notación. El swing retrasa todas las notas que empiezan en la corchea débil del tiempo, también después de una nota con puntillo, una ligadura de prolongación o un silencio.

En la vista cde, una indicación completa tiene prioridad sobre una nota de adorno: `{f}g` es un sol en forte. La nota de adorno fa se escribe `{f_}g`.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Más signos para teclado.** Estos signos proceden de ediciones impresas para teclado. Los adornos usan las notas de la tonalidad y caben dentro de la nota escrita.

| Escribe | Significado (notas de ejemplo en do mayor) |
| --- | --- |
| `{mo~}5` | Mordente superior largo: G A G A G |
| `{mo+}5` | Mordente superior que termina desde abajo: G A G F G |
| `{upprall}5` | Desde la nota inferior y luego dos veces desde arriba: F G A G A G |
| `{upmordent}5` | Igual, con una subida más desde abajo al final: F G A G A G F G |
| `{downprall}5` | Desde arriba, pasando por la nota inferior: A G F G A G |
| `{downmordent}5` | Igual, con una subida más desde abajo al final: A G F G A G F G |
| `{prallmordent}5` | Dos veces desde arriba y luego una desde abajo: A G A G F G |
| `{downprall+}5` | `{downprall}` con la nota inferior un semitono más alta: A G F♯ G A G |
| `{prallmordent+}5` | `{prallmordent}` con las dos notas vecinas un semitono más altas: A♯ G A♯ G F♯ G |
| `{mordentturn}5` | Un mordente inferior y después un grupeto retardado |
| `5 {lateturn+}5~` | Grupeto en una nota unida por ligadura de prolongación: la nota se mantiene durante el primer tercio y después viene el grupeto con las dos notas vecinas un semitono más altas |
| `{ap+}[531]` | Un solo arpegio de la nota más grave a la más aguda a través de las dos manos; se escribe en el acorde de cada mano |
| `{lowerstaff}58` | En `<rh>`: imprime la nota en el pentagrama de la mano izquierda. La sigue tocando la mano derecha. |
| `:\|{fe}` | Calderón encima y debajo de la barra de repetición de una parte de teclado. Solo se imprime; ninguna nota se alarga. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Rangos.** Una marca de cierre después de la última nota convierte `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` o `{fe}` en un rango que abarca todas las notas hasta el cierre: `{st}1 2 3 4{/st}`. Un prefijo sin su propia marca de cierre sigue afectando a una sola nota. Los rangos pueden cruzar las barras de compás y combinarse: `{st}{ac}1 2{/ac} 3{/st}`. Los matices dinámicos no tienen forma de rango, porque un matiz dura hasta el siguiente.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

Las **notas guía** se tocan, pero no se cantan, como una introducción escrita en el pentagrama de la voz. `{cu}` … `{/cu}` las imprime en tamaño normal y `{cu-}` … `{/cu-}`, en pequeño. Suenan con el piano, Chimera nunca las canta y las filas de letra las saltan, así que la letra no necesita `*` para ellas. Donde las notas guía coinciden con notas cantadas, escríbelas en otra capa (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` y `{cs}` pertenecen a la nota anterior del pentagrama y necesitan una nota después; no cambian las duraciones. Un pasaje coral con indicaciones de tempo en palabras, un matiz editorial, una respiración, una cesura y letra encima del pentagrama:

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

## 10. Batería y percusión

`<d>` es una batería y `<r>`, un pentagrama de percusión de una sola línea. En `<d>` cada instrumento es una letra; los números del 1 al 9 escriben las mismas letras.

| Tecla | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Letra | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Sonido | bombo | caja | hi-hat cerrado | tom grave | tom medio | tom agudo | crash | ride | hi-hat abierto |

La mayúscula añade un acento (`S`). `[kx]` suenan a la vez, `(k_s_x_)` es un tresillo, `{s}s` un golpe de adorno, `{tm}s` un redoble y `0` un silencio. `·` deja un tiempo en silencio sin dibujar el silencio. `<ly:d>` sirve para escribir la digitación de las baquetas, como `R L R L`. Otros golpes: `sb` nota fantasma en la caja, `s#` golpe de aro (cross-stick), `kb` bombo acústico, `xb` hi-hat con el pedal, `r#` campana del ride, `c#` splash y `rb` plato china.

En `<r>` los números son instrumentos de percusión. `b` o `#` después del número da otro sonido:

| Número | solo | con `b` | con `#` |
| --- | --- | --- | --- |
| `1` | maracas | cabasa | vibraslap |
| `2` | cencerro | agogó grave | agogó agudo |
| `3` | triángulo abierto | triángulo apagado | conga grave |
| `4` | bongó agudo | bongó grave | conga aguda abierta |
| `5` | güiro corto | conga aguda apagada | güiro largo |
| `6` | caja china aguda | caja china grave | timbal agudo |
| `7` | palmada | silbato corto | silbato largo |
| `8` | claves | cuíca apagada | timbal grave |
| `9` | pandereta | pandereta apagada | cuíca abierta |

Las letras de la batería también sirven en `<r>`, donde `t` es una pandereta. En `<d>`, un instrumento de percusión se escribe con su nombre entre llaves, como `{claves}`, `{hi-bongo}` o `{hand-clap}`.

**Indicaciones.** Las dos filas admiten `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` y los matices, reguladores y rangos de la sección 9: `{mf}c--- | {f}c--- |` o `{st}1 2{/st} {ac}8 {fe}0 |`. El acento hace sonar más fuerte el mismo sonido. Aquí no se usan ligaduras de expresión ni adornos de altura como `{tr}`.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tablatura de guitarra

Una fila de tablatura fija las cuerdas y los trastes exactos. Una posición entre llaves recorre las cuerdas de la más grave (cuerda 6) a la más aguda (cuerda 1); `-` deja una cuerda sin tocar y `x` es un ataque con la cuerda apagada. Los trastes del 0 al 11 son `0123456789AB`; un punto encima suma 12.

Escribe `_` o `__` después de la posición. Script pone una o dos líneas debajo de cada traste tocado y de cada `x` apagada. Por ejemplo, `{-3----}_` se convierte en `{-3̲----}` y `{0--23-}__` en `{0̳--2̳3̳-}`. Para una corchea con puntillo, escribe `_'`. El apóstrofo va una sola vez, después de la llave de cierre, como en `{-3̲----}'` o `{-3̲2̲0̲1̲0̲}'`. Una negra con puntillo se escribe `{x32010}'`. El `-` que alarga la duración va al final, como en `{x32010}'-`.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` y `<capo=2>` configuran el instrumento antes de la tablatura. En la vista cde, los mismos trastes se escriben con letras (`{-dcaba}`). La gramática completa de la tablatura, con los laúdes y las órdenes dobles, está en la referencia de tablatura del editor.

Una fila de tablatura puede continuar en otra línea: una línea justo debajo que empieza con una posición continúa la fila sin una etiqueta nueva. Unas llaves cortas como `{ff}` o `{2}` al principio de una línea son un prefijo de expresión o de adorno, no una posición.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Dos puntos encima (uno al lado del otro) suman 24. Un número antes de una posición fija esa nota en esas cuerdas: `<tb:g1> 1{----1-} 3{----5-} |`.

En un pentagrama de guitarra, los números de dedo y de cuerda (sección 9) guían la tablatura automática: `{f0}` pide una cuerda al aire, `{f1}`–`{f4}` una nota pisada y `{sN}` la cuerda N. Las posiciones escritas en la tablatura no se mueven.

<a id="12-document-options"></a>

## 12. Opciones del documento

| Etiqueta | Efecto |
| --- | --- |
| `<voicing=full>` | Voicing inteligente (Smart voicing): las funciones eligen una conducción de voces fluida a lo largo de la frase. Las notas superiores y los bajos escritos no cambian. |
| `<voicing=off>` | Valor por defecto: cada función usa su disposición cerrada debajo de su nota superior. Si las cuatro voces no pueden contener todas las notas, se omite primero la quinta justa y después la fundamental de un acorde de séptima. La tercera y la séptima se mantienen, y un aviso indica que falta una nota. |
| `<fifth=omit>` / `<fifth=keep>` | El voicing inteligente puede omitir la quinta justa / la conserva |
| `<doubling=omit>` / `<doubling=allow>` | Sin duplicar notas en las voces interiores / se permiten las duplicaciones |
| `<third=omit>` | Acordes sin tercera (power chords) |
| `<temperament=just>` | Afinación de la reproducción: `equal` (por defecto), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 en Hz, 380–480 (440 por defecto) |

Sin las etiquetas de quinta, duplicación y tercera, el voicing completo (full) conserva los acordes completos. Si escribes una de ellas, escribe tanto `fifth` como `doubling` para que el resultado quede explícito.

<a id="13-typed-and-displayed-forms"></a>

## 13. Lo que escribes y lo que se muestra

El editor muestra algunas marcas como símbolos combinados. Las dos grafías significan lo mismo y los archivos pueden usar cualquiera de ellas.

| Se escribe | Se muestra |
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

Una alteración se guarda como un solo trazo combinado en la posición de la alteración, sin importar el orden en que se escribió: `4#9`, `49#` y `4̇#` se convierten en `4̸̇`; `3b9` se convierte en `3̶̇`. Para buscar sostenidos o bemoles en un archivo guardado, busca el trazo (U+0338 para el sostenido, U+0336 para el bemol). El texto pegado en forma Unicode compuesta, como `ḃ` o `ḅ`, se lee como `b` con el punto de octava combinado.

<a id="14-writing-a-correct-script"></a>

## 14. Cómo escribir un script correcto

Esta sección reúne los errores más frecuentes de las personas y de los asistentes de IA, cada uno con la regla que lo evita.

### En qué octava está un número

Los números solos, `1`–`7`, están en una misma octava. Esa octava empieza en la tónica de la tonalidad, que se encuentra a la altura del do central (C4) o por encima, pero por debajo de C5. Un `8` o un `9` después de un número lo baja o lo sube una octava; nunca son grados.

| Tonalidad | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| La menor (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Ningún pentagrama cambia el registro por ti: un `1` en `<b>` o `<lh>` es la misma altura que un `1` en `<s>`. Escribe el bajo y la mano izquierda con `8` u `88`. Registros habituales, con los números de Do mayor: soprano `1`–`59` (C4–G5), contralto `58`–`29` (G3–D5), tenor `18`–`5` (C3–G4), bajo `388`–`1` (E2–C4); mano izquierda del piano, aproximadamente `188`–`1` (C2–C4). Los acordes cifrados escritos en un pentagrama (`[C]`, `[Am]`) suenan alrededor del do central en cualquier pentagrama, por lo que la mano izquierda y el bajo se escriben con números.

### Contar un compás

Cuenta cada compás en negras. La suma debe coincidir con el compás indicado: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Solo la anacrusa `<m0>` es más corta.

| Compás de 4/4 | Cuenta | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | correcto |
| `3- 2 1-` | 2 + 1 + 2 = 5 | sobra un tiempo |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | correcto |

En 6/8, un tiempo es una negra con puntillo: `1' 2'`, `1_2_3_ 4_5_6_` y `1--` son compases completos.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Una letra que encaja

En cada compás, las sílabas más los signos `_` y `*` deben sumar las notas de ese compás; los silencios y la segunda nota de una ligadura de prolongación no llevan sílaba. Conserva en la fila de letra las barras de compás de la música. El coreano, el japonés y el chino llevan un carácter por nota, separados por espacios.

### Casillas de repetición

`|>` marca solo el comienzo de la primera casilla, que se cierra con `:|`. La segunda casilla empieza justo después de ese signo de repetición y no lleva ninguna marca de apertura: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Solo una segunda casilla de más de un compás necesita `>|` (o `>||`) al final. Una ligadura de prolongación hacia la segunda casilla (`~` en su primera nota) continúa la nota anterior a `|>`.

### Guitarra

Una fila de tablatura es la parte de guitarra completa: imprime el pentagrama y la tablatura, y además suena. No escribas otra vez los mismos acordes en una línea de pentagrama `<g>`, o la guitarra los tocará dos veces. En una posición, `-` es una cuerda que no se toca y `x` es un golpe percusivo con la cuerda apagada: el acorde de Re mayor al aire es `{--0232}`, no `{xx0232}`.

### Lista de comprobación breve

1. Una línea de ajustes con tempo, compás y tonalidad; las tonalidades menores terminan en `m`.
2. Cada línea de música empieza con la etiqueta de su pentagrama; `<p>`, `<guitar>` y `<drum>` van solos en su línea.
3. Cada compás de cada pentagrama suma lo que indica el compás, y todos los pentagramas de un sistema tienen el mismo número de compases.
4. El bajo y la mano izquierda usan `8` u `88`; las voces conservan su orden y su registro.
5. En las tonalidades menores, `3b`, `6b` y `7b` para la escala menor natural; `7` solo para la sensible.
6. La letra encaja con las notas compás por compás.

---

Gramática de TonalScript © 2026 el proyecto TonalScript. Este documento se publica bajo la licencia [Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Puedes compartirlo y adaptarlo, también con fines comerciales, siempre que cites la autoría. La licencia no cubre los nombres «TonalScript» y «TonalPad».
