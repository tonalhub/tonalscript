# Gramática de TonalScript

TonalScript escribe música como texto plano: melodía, ritmo, armonía, letras, tablas de acordes, guitarra TAB y batería. Un archivo TonalScript se puede leer en cualquier editor de texto, se puede escribir a mano o con un asistente del AI y se abre en el [editor de TonalScript](https://app.tonalscript.com) como notación y sonido.

Esta guía describe la **gramática 1.0** de TonalScript 0.20 (diciembre de 2026). Todos los ejemplos completos en bloques `tonalscript` se han comprobado con el motor de TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Índice: [Documento](#1-document) · [Altura de las notas](#2-pitch) · [Ritmo](#3-rhythm) · [Acordes y armonía](#4-chords-and-harmony) · [Pentagramas y capas](#5-staves-and-layers) · [Letra, cifrado de acordes y texto de partitura](#6-lyrics-chord-charts-and-score-text) · [Forma y repeticiones](#7-form-and-repeats) · [Signos de octava](#8-octave-signs) · [Articulación y expresión](#9-articulation-and-expression) · [Batería y percusión](#10-drums-and-percussion) · [Tablatura de guitarra](#11-guitar-tab) · [Opciones del documento](#12-document-options) · [Formas de entrada y de visualización](#13-typed-and-displayed-forms) · [Notación obsoleta](#14-retired-spellings) · [Cómo escribir un script correcto](#15-writing-a-correct-script)

<a id="1-document"></a>

## 1. Documento

Un documento es una secuencia de líneas. Las etiquetas están escritas entre paréntesis angulares: `<tempo=84>`, `<s>`, `<ly>`.

| Línea | Significado |
| --- | --- |
| `# Title` | Título. `## Subtitle`, `### Composer`, `#### Lyricist`, `##### Arranger` y `###### Copyright` funcionan de la misma manera: escribe el nombre solo, un nivel por línea. La primera línea de cada nivel cuenta. |
| `<tempo=84> <4/4> <1=C>` | Configuraciones: tempo de negra, tipo de compás y tonalidad. |
| `<m1>` | Comienza el compás 1 y un nuevo sistema de pentagramas musicales. `<m2>`, `<m3>`… iniciar medidas posteriores. |
| `<s> 1 2 3 5 \|` | Una línea musical: una etiqueta de pentagrama musical, luego notas. |
| cualquier otra línea de palabras | Texto plano. Nunca suena y no aparece en la partitura. |

Una línea de notas sin etiqueta continúa el pentagrama musical escrito encima (pentagrama musical 1 si no hay ninguno), incluso después de una línea en blanco. Comience cada línea musical con su etiqueta de pentagrama musical y mantenga las notas fuera de los párrafos en prosa.

### Configuración

- Tempo `<tempo=84>`: negras por minuto, 30–240. Las palabras de tempo pueden aparecer antes del número o solas: `<tempo=Allegro 120>` imprime *Allegro* en negrita con ♩ = 120, y `<tempo=Andante mosso>` imprime las palabras y mantiene el tempo en ejecución (60 cuando abre la pieza). Las palabras comienzan con una letra; un número final es siempre el tempo, así que escriba "Tempo I", no "Tempo 1".
- tipo de compás `<3/4>`, `<6/8>`: numerador 1–16, denominador 2, 4, 8 o 16.
- Tonalidad  `<1=C>`, `<1=F#>`, `<1=Bb>`; Final de tonalidad menor en `m`: `<1=Am>`, `<1=C#m>`.

Un ajuste colocado después de una etiqueta de compás cambia a partir de ese compás, para todos los pentagramas musicales: `<m5><tempo=90><3/4><1=G>`. Después de una línea en blanco y con una fila de pentagrama musical justo debajo, dicha línea también comienza el pasaje en ese compás, como una línea `<m5>` desnuda: una fila de voz o letra escrita allí por primera vez, como `<s.2>`, comienza en el compás 5. Entre las filas de un pasaje solo cambia la configuración.

### Anacrusa

`<m0>` es una medida de anacrusa con su longitud real. `<m1>` lo sigue.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

<a id="2-pitch"></a>

## 2. Altura de las notas

### Grados de la tonalidad

`1` – `7` son los grados de la escala mayor sobre la nota tónica de la tonalidad musical, `0` es un silencio. En C, `1` es C4 (C medio).

| escribir | Significado |
| --- | --- |
| `1 2 3 4 5 6 7` | En C: C D E F G A B. |
| `19` / `18` | Una octava arriba/abajo. `199` está dos octavas por encima. Las marcas opuestas se cancelan: `198` = `1`. |
| `4#` / `7b` | Un semitono arriba/abajo. Se permiten `##` y `bb`. |
| `0` | Descanso |

El mismo número significa el mismo tono musical dondequiera que aparezca: en una melodía, como la nota superior de un acorde o como su bajo.

En una tonalidad menor, los números conservan los grados de la escala mayor con la misma tónica. Escribe la escala menor natural como `1 2 3b 4 5 6b 7b`. En A menor, `3` es C♯ y `3b` es C. No se rebaja ningún grado automáticamente.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Letras: nombres de notas

El editor puede mostrar y editar la misma música con nombres de notas en lugar de números (vista cde ). Las letras son `c d e f g a h`; `h` es B y `hb` es B♭, como en Alemania y gran parte de Europa. Las letras desnudas siguen la firma de la tonalidad musical: en A mayor, `a h c d e f g` es A B C♯ D E F♯ G♯. Escriba `♮` para un natural, `#` y `b` para un sostenido o bemol absoluto. Las marcas de octava `9` / `8` y cada marca de ritmo funcionan como con números.

Los números son la forma almacenada de un archivo TonalScript; el editor traduce entre las dos vistas y el cambio nunca cambia la música. Elija lo que lea más fácilmente en la pantalla, pero escriba los archivos y el AI responda en números: un archivo de texto plano escrito en letras no se reproduce (un `d` simple se leería incluso como el acorde d). Los trastes de letras TAB como `{-dcaba}` son la excepción y se leen igual en un archivo.

<a id="3-rhythm"></a>

## 3. Ritmo

Una nota sin marca dura una negra. Las marcas de duración van después de la altura.

| escribir | Significado |
| --- | --- |
| `1` | Negra |
| `1_` `1__` `1___` | Octavo, decimosexto, 32º. Cada `_` reduce a la mitad el valor. |
| `1'` | Punteado: `1'` es un cuarto con puntillo, `1_'` un octavo con puntillo. |
| `1-` `1--` `1---` | Cada `-` suma un cuarto: mitad, mitad punteada, entero. |
| `1_ 1_~` | Ligadura de prolongación: El signo `~` va en la segunda nota, que repite la misma altura. |
| `(1_2_3_)` | Tresillo: tres notas iguales en tiempo de dos. |
| `0` `0_` `0-` | Los descansos toman la misma nota. |
| `\|` | líneas de medida. `\|\|` es una doble medida. |

Las notas breves escritas juntas comparten un haz: `1_2_3_4_`. Un espacio inicia un nuevo grupo de vigas: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Acordes y armonía

### notas juntas

Las notas entre paréntesis suenan juntas, escritas de arriba a abajo o en cualquier orden: `[531]` es G E C en C. El corchete lleva marcas de ritmo después: `[531]-` es una blanca.

### Símbolos de acordes en un pentagrama musical.

Una letra mayúscula después de `[` es un símbolo de acorde que suena: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Utilice raíces internacionales (B es B natural, Bb es B♭). Las letras minúsculas entre corchetes son notas literales sólo en la vista cde del editor; en un archivo escríbalos como números (`[531]`). El acorde mayor A con una sexta añadida se escribe como séptima menor sobre el mismo bajo, `[Am7/C]`, no `[C6]`. Se aceptan grafías comunes como `CM7`, `C^7`, `Cmin7`, `Cø7` y `C°7`.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funciones armónicas

Una función nombra un acorde por su papel en la tonalidad. Las mayúsculas son mayores y las minúsculas menores.

| escribir | En C mayor |
| --- | --- |
| `T` `S` `D` | Tónico C, subdominante F, dominante G (mayor) |
| `t` `s` `d` | C menor, F menor, G menor |
| `DD` / `SS` | Dominante de la dominante (D mayor) / subdominante de la subdominante (B♭ mayor) |
| `Tp` `Sp` `Dp` | Acordes menores relativos: A menor, D menor, E menor |
| `TP` | A mayor |
| `Tg` `Dg` | Acordes contrarelativos: E menor, B menor |
| `N` / `n` | Un semitono arriba: D♭ mayor / D♭ menor |
| `Dv` | Disminuido: B D F |
| `Dvv` | Séptimo disminuido: B D F A♭. `DV` es el mismo acorde. |

Cómo cada letra después de la primera mueve el acorde:

| carta | De un acorde mayor | De un acorde menor |
| --- | --- | --- |
| `p` / `P` | Baja la fundamental una tercera menor | Sube la fundamental una tercera menor |
| `g` / `G` | Sube la fundamental una tercera mayor | Baja la fundamental una tercera mayor |
| `N` / `n` | Sube la fundamental un semitono | Sube la fundamental un semitono |
| `v` | Sube la fundamental una tercera mayor y forma un acorde disminuido | Conserva la fundamental y forma un acorde disminuido |
| `v` después de `v` | añade la séptima disminuida |  |

Una letra de relación mayúscula da un acorde mayor, una pequeña un acorde menor. Reglas:

- Una ruta tiene como máximo tres letras, sin contar `v`.
- Sólo `DD` y `SS` repiten una letra. Otro `T`, `S` o `D` inicia un nuevo acorde: `TSD` son tres acordes, `T S D`.
- Las letras de relación no se repiten: `Tpp` no es un acorde.
- El ritmo viene después del camino: `T_` es un acorde de corchea, `T_S_D_` tres acordes de corchea.

Color y séptimas , escrito después de la ruta:

| escribir | Acorde en C |
| --- | --- |
| `T'` / `T"` | Acorde de séptima C E G B♭ ( C7 ) / séptima mayor C E G B ( Cmaj7 ) |
| `T~` | Cuarto suspendido C F G |
| `T9` | Segundo suspendido C D G |
| `T99` | C aumentada E G♯ |
| `T8` / `T88` | Soltar 2 / soltar 3 sonorización |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–Función–Bajo ( SFB )

Un número antes de la función es la nota superior  ; el acorde se construye debajo de él. Un número después de la función es el bajo  . Una figura al final elige una inversión en lugar de escribir el bajo.

| escribir | Resultado en C |
| --- | --- |
| `5T` | C mayor con G arriba: G E C |
| `19T` | C5 arriba: C5 G4 E4 |
| `5T1.` | G en la parte superior, C4 escrito en el bajo |
| `19T18.` | C5 G4 E4 sobre C3 |
| `T.` `T,` `T:` `T;` | Bajo en la fundamental, tercera, quinta, séptima. |
| `T/` `T\` | Bajo en el segundo, el cuarto. |

Una figura coloca su bajo en el registro más cercano debajo del acorde. Un acorde tiene como máximo cuatro notas sonoras.

Una nota alta fuera de una tríada simple lo completa: `4T` es una cuarta suspendida ( C F G ), `7T` agrega la séptima mayor, `6T` toca el acorde en 6 ( A menor, escrito `6Tp` ) y `2T` mantiene la tercera como novena agregada ( C E G D). Victoria de marcas explícitas: `2T9` es un segundo suspendido.

La armonía dura tanto como la primera nota superior, en caso contrario la primera nota baja, en caso contrario el ritmo propio de la función (por defecto una cuarta parte).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Pentagramas y capas

| Etiqueta | pentagrama musical |
| --- | --- |
| `<1>` `<2>` `<3>` | Pentagramas musicales generales, clave de sol, en orden numérico |
| `<s>` `<a>` `<t>` `<b>` | Soprano, alto, tenor (agudos 8vb), bajo |
| `<p>` luego `<rh>` y `<lh>` | Pentagrama musical de piano de cola con mano derecha e izquierda |
| `<g>` | Pentagrama musical de guitarra con TAB |
| `<d>` / `<r>` | Batería / percusión de una línea |

Un número después de la letra nombra otro pentagrama musical de ese tipo (`<s2>`, `<rh2>`). Un punto añade una capa independiente (voz) en el mismo pentagrama musical: `<s.2>`, `<rh.2>`. Las etiquetas de instrumentos en su propia línea eligen el sonido: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` y otros.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Capas continuas

Una capa puede tomar su bajo de otra capa: escriba `bass=` y el nombre de la capa en la etiqueta de capa. Cada función escrita sin nota superior, bajo o figura se ubica sobre la nota que suena en esa capa de bajo cuando comienza, y esa nota de bajo elige la inversión (fundamental, tercera, quinta o séptima; cualquier otra nota mantiene la posición fundamental). La capa reproduce tres voces superiores en posición cercana desde F3 hacia arriba; solo la capa de bajo toca el bajo.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Aquí, la segunda `T` se ubica sobre la E3 y se convierte en `T,`. Un `D` sobre el séptimo (F debajo de G) lee V⁴₂. Las funciones con números escritos o una cifra los mantienen exactamente. Escriba `bass=` una vez; Las líneas posteriores pueden usar el simple `<rh.2>`. La voz inteligente (`<voicing=full>`) aún elige entre las voces sobre ese bajo. Con Smart voicing y `<doubling=omit>` las voces superiores no repiten la clase musical de la nota del bajo, por lo que nunca se mueven en octavas con el bajo: una tríada mantiene sus otros dos tonos (sobre un bajo fundamental, tercera y quinta). Luego, `<fifth=omit>` baja la quinta sólo donde quedan dos tonos superiores, como en un acorde de séptima (tercera y séptima).

Las etiquetas de acordes siguen la misma regla en todas partes: cuando el bajo de otro pentagrama musical es el séptimo de un acorde escrito, el análisis lee el séptimo acorde. Esto también se aplica cuando la voz inteligente omite la quinta del acorde.

### Capas superiores y emparejamiento de manos de piano.

Una capa superior es el espejo de una capa continua: escriba `top=` y el nombre de una capa. Cada función escrita sin su propia nota superior se ubica debajo de la nota que suena en esa capa cuando comienza. La capa nombrada toca esa nota superior; la capa superior toca un acorde que una mano puede alcanzar debajo de ella: el bajo en el rango de graves (aproximadamente E2 – D3) y dos notas internas cerca del bajo, todas debajo de la nota superior. Una función sin figura está en posición raíz; Las figuras y los números de bajo escritos todavía eligen el bajo. Una nota superior que no es un tono de acorde (una nota pasajera) sólo establece el registro. Donde descansa la capa nombrada, el acorde permanece bajo y reproduce cada tono del acorde. Una capa toma `bass=` o `top=`.

En un pentagrama musical de piano de cola (`<p>`), las dos manos se emparejan sin atributo. Una función básica en `<lh>` se encuentra debajo de la nota de la mano derecha exactamente como en `top=`, y una función básica en `<rh>` se encuentra sobre la nota de la mano izquierda exactamente como en `bass=`. Las capas se emparejan por número (`<rh.2>` con `<lh.2>`). Cuando ambas manos escriben funciones, nada se empareja. Las notas altas escritas, los bajos escritos y los acordes entre corchetes permanecen exactamente como están escritos. Escriba `top=` o `bass=` para otra capa, o para partes de órgano, clavecín y coro, que nunca se emparejan automáticamente.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Aquí la mano izquierda toca G2 D3 G3 bajo B4, C3 E3 G3 bajo A4, D3 F♯3 A3 bajo G4, y G2 D3 B3 bajo F♯4, que es una nota pasajera: el acorde sigue siendo una tónica simple.

Cada pentagrama musical mantiene su propia línea de tiempo. Las etiquetas de medida alinean los pentagramas musicales: escriba `<m2>` antes del segundo compás de cada pentagrama musical, o coloque una línea `<m2>` independiente antes de los pentagramas musicales de ese sistema.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Letra, cifrado de acordes y texto de partitura

Las filas de datos siguen el pentagrama musical al que pertenecen. Un objetivo después de `:` nombra explícitamente el pentagrama musical.

| Fila | Significado |
| --- | --- |
| `<ly> …` | Letra, una sílaba por nota. `<ly:s>` está dirigido a la soprano, `<ly2:s>` es el verso 2. `<ly^:s>` imprime la fila encima del pentagrama musical. |
| `<ch> …` | Símbolos de acordes que se muestran encima del pentagrama musical. Silencioso. |
| `<fn> …` | Funciones mostradas como números romanos debajo del pentagrama musical inferior. Silencioso. |
| `<tx> … </tx>` | Texto de la partitura, en una línea. |
| `<pd> …` | Pedal de sostenido (piano) o let ring (guitarra), una marca por nota. Datos silenciosos. |
| `<tb:g1> …` | Guitarra TAB para pentagrama musical `g1` (sección 11). |

Letras de . Separa sílabas con espacios y mantiene las líneas de compás de la música. Un guión final une una palabra ( `Morn- ing` ), `_` extiende la sílaba anterior sobre la siguiente nota y `*` omite una nota. Un `^` después del verso ( `<ly^:s>`, `<ly2^:s.2>` ) imprime esa fila encima del pentagrama musical, como para un solo que comparte pentagrama musical con el coro.

Tablas de acordes . Solo en un compás de acordes, los acordes dividen el compás de manera uniforme: en 4/4, `[C] [G]` coloca a G en el tiempo 3. Con una marca de retención, silencio o ritmo en el compás, los acordes usan ritmo de nota: un acorde sin marcar es un cuarto, cada `-` lo mantiene un cuarto más y `0` es un cuarto de silencio, por lo que `[C] - - [G]` coloca a G en el tiempo 4. `·` esconde un acorde en su ritmo. Una fila `<ch>` es sólo una etiqueta; para escuchar acordes, escríbalos en un pentagrama musical.

Funciones en un gráfico. `<fn> T | D' T |` etiquetas I, V⁷, I en C. En una fila `<fn>`, `D` significa el dominante; en una fila `<ch>`, `D` es el acorde mayor D. Una fila `<fn>` mantiene el mismo ritmo que una fila de acordes: `<fn> T - - D |` pone I en el tiempo 1 y V en el tiempo 4, y `T_` o `D__` acortan una función como en un pentagrama musical. Los corchetes en una fila `<fn>` son símbolos de acordes literales; escribir funciones desnudas.

Texto de partitura. `<tx> rit. </tx>` en su propia línea va en el primer compás de la línea musical de arriba; `<tx> <m5> a tempo </tx>` nombra la medida. Dentro de una línea musical marca ese ritmo. Entradas de conjunto como "Tutti", "Solo", " S solo" o "Chor" impresas en negrita, y direcciones de interpretación como "cresc.", "dim.", "rit.", "poco a poco cresc". o "(cresc.)" en cursiva.

Pedales . Una fila de `<pd>` contiene una marca por ataque de nota: `P` presiona el pedal de sostenido en esa nota (escrito de nuevo mientras está presionado, cambia de pedal), `*` lo suelta después de esa nota y `-` lo deja como está. `|` puede separar medidas. En un piano ambas manos comparten el pedal y se imprime como Ped. paréntesis; en un pentagrama de guitarra, la misma fila deja sonar las notas. La reproducción, la exportación del MIDI y la salida del MIDI lo siguen (CC64). Nunca cambia las notas. En el órgano, clavecín y otros teclados sin pedal de sostenido, la fila se mantiene pero oculta y silenciosa.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

Filas multilínea. Una fila de letra, acorde o pedal cerrada con su propia etiqueta y una barra diagonal puede abarcar varias líneas y leerse como una fila: `<ly:1> …`… `</ly:1>`, `<ch> …`… `</ch>`, `<pd:rh> …`… `</pd:rh>`. Las etiquetas del pentagrama musical nunca se cierran. Una fila TAB se ajusta sin una etiqueta de cierre: una línea sin etiquetar directamente debajo de ella que comienza con una forma TAB continúa en la misma fila (sección 11).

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

| escribir | Significado |
| --- | --- |
| `\|: … :\|` | Repetir una vez (dos pasadas) |
| `:\|*3` | Tres pasadas en total ( 2–16 ) |
| `\|>` … `:\|` | Primer final. El segundo final sigue al signo de repetición; `>\|` cierra un segundo final más largo, `>\|\|` con corchete cerrado. |
| `%` | Repetir el compás anterior, solo en su compás. |
| `\|\|` | Doble medida |
| `<m8><d.c. al fine>` | Saltos a un compás: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Tramo A de la medida 1. `@[>ABBA]` establece el orden de reproducción. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

Un vínculo de notas ( `~` ) en la primera nota del segundo final continúa la nota escrita antes del primer final, no la última nota del primer final. Aquí ambas terminaciones contienen el C del segundo compás:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Signos de octava

`<+8>` reproduce la siguiente música de ese pentagrama musical una octava más alta y dibuja 8va; `<-8>` una octava más baja con 8vb. `<+0>` vuelve al registro normal. Los carteles se reemplazan entre sí y nunca se apilan; no tienen etiqueta de cierre.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articulación y expresión

Una ligadura de fraseo encierra dos o más notas en estrellas individuales. Cada dos marcas son un prefijo de llave escrito directamente antes de la nota, acorde o función que marca. Pila de prefijos: `{mf}{st}1`, `{p}*1_2_ 3*`.

| escribir | Significado |
| --- | --- |
| `*1_2_ 3*` | insulto de fraseo |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, acento, marcato, fermata |
| `{ppp}` … `{fff}` | Dinámica: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dinámica editorial: juega como el simple y se imprime entre paréntesis |
| `3 {br}4` | Marca de aliento después de 3: escríbala antes de la nota que sigue al aliento |
| `3 {cs}4` | Cesura después de 3, escrita de la misma manera |
| `{ap}[531]` | acorde arpegiado |
| `{2}1` `{32}1` | Notas de gracia antes de la nota. |
| `{tr}3` | Trino con el vecino superior de la escala; `{tr#}` / `{trb}` modificarlo |
| `{mo}` / `{mo/}` | Mordiente superior/inferior |
| `{tm}` `{tm/}` `{tm//}` | Trémolo en 32, octavos, dieciseisavos |
| `{tn}5` / `{tn/}5` | Giro/giro invertido; `{tn#}` / `{tnb}` modifican el vecino superior |
| `{cr}1` … `{/cr}4` | horquilla creciente; `{/cr}` lo cierra antes de la nota donde se detiene. |
| `{dim}1` … `{/dim}4` | Horquilla diminuendo, cerrada igual |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Dinámica de acento en una nota; `{fp}` continúa piano |
| `{fe}0` `{f}0` | Una fermata o una dinámica de descanso |
| `{ca}4` / `{(ca)}4` | Cortesía accidental, simple o entre paréntesis; el sonido no cambia |
| `{f0}` … `{f5}` | Número de dedo (cadena abierta 0 =); en un acorde un dígito por nota desde abajo: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Número de cadena encerrado en un círculo; `{f2}{s3}5` combina ambos |
| `·` `·_` `·'` | Resto invisible: mantiene el tiempo de una capa y no imprime nada |

Los acentos suenan más fuertes y las notas entrecortadas la mitad de tiempo. Una horquilla también termina antes de la siguiente dinámica o horquilla de su parte. Una dinámica suena con voz propia; una voz sin dinámica propia sigue las marcas de las otras voces en su pentagrama musical. `<groove=swing>` o `<groove=inegal>` cambia la interpretación, no la notación. El swing retrasa cada nota que comienza en una octava fuera de tiempo, también después de una nota con puntillo, un empate de notas o un silencio.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

Gamas . Un cerrador después de la última nota convierte a `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` o `{fe}` en un rango sobre cada nota hasta el cerrador: `{st}1 2 3 4{/st}`. Un prefijo sin su propio cierre todavía marca una nota. Los rangos pueden cruzar medidas y apilarse: `{st}{ac}1 2{/ac} 3{/st}`. Las dinámicas no tienen forma de rango, ya que una dinámica dura hasta la siguiente.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

Las notas de entrada se tocan pero no se cantan, como una introducción escrita en un pentagrama musical vocal. `{cu}`…`{/cu}` los imprime en tamaño normal y `{cu-}`…`{/cu-}` pequeño. Tocan el piano, Chimera nunca los canta y las filas de letras se los saltan, por lo que las letras no necesitan `*` para ellos. Cuando las notas de referencia se superpongan a las notas cantadas, escríbalas en otra capa (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` y `{cs}` pertenecen a la nota anterior del pentagrama musical y necesitan una nota después de ellas; no cambian el tiempo. Un pasaje coral con palabras de tempo, una dinámica editorial, un respiro, una cesura y letra sobre el pentagrama musical:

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

`<d>` es una batería, `<r>` es un pentagrama musical de percusión de una línea. Cada instrumento es una letra; Los números 1–9 escriben las mismas letras.

| tonalidad | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| carta | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| sonido | patada | trampa | charles cerrado | Tom bajo | medio tom | alto tom | accidente | montar | charles abierto |

Las mayúsculas añaden un acento (`S`). `[kx]` golpea juntos, `(k_s_x_)` es un triplete, `{s}s` un golpe de gracia, `{tm}s` una tirada y `0` un descanso. `·` mantiene un ritmo en silencio sin descansar. En `<r>`, `t` es una pandereta. `<ly:d>` escribe pegado como `R L R L`. Otros golpes: Caja fantasma `sb`, baqueta cruzada `s#`, bombo acústico `k̶`, charles de pedal `x̶` y campana de paseo `r̸`.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tablatura de guitarra

Una fila TAB contiene cuerdas y trastes exactos. Una forma entre llaves enumera las cadenas desde la más baja (cadena 6) hasta la más alta (cadena 1); `-` deja una cadena en silencio, `x` es un ataque silenciado. Los trastes 0–11 son `0123456789AB`; un punto arriba agrega 12. La duración sigue las llaves.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` y `<capo=2>` configuran el instrumento antes que el TAB. En la vista cde los mismos trastes están escritos con letras (`{-dcaba}`). La gramática TAB completa, incluidos laúdes y cursos emparejados, se encuentra en la referencia TAB del editor.

Una fila TAB puede ajustarse: una línea directamente debajo de ella que comienza con una forma continúa la fila sin una nueva etiqueta. Una llave corta como `{ff}` o `{2}` al inicio de una línea es una expresión o prefijo de gracia, no una forma.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Dos puntos arriba agregan 24. Un número antes de una forma fija esa nota a esas cadenas: `<tb:g1> 1{----1-} 3{----5-} |`.

En un pentagrama musical de guitarra, los números de dedos y cuerdas (sección 9) guían el TAB automático: `{f0}` pide una cuerda al aire, `{f1}` – `{f4}` para una nota con traste y `{sN}` para la cuerda N. Las posiciones escritas de TAB no se mueven.

<a id="12-document-options"></a>

## 12. Opciones del documento

| Etiqueta | Efecto |
| --- | --- |
| `<voicing=full>` | Voz inteligente: las funciones eligen una voz suave que guía una frase. Las notas altas y bajas escritas permanecen fijas. |
| `<voicing=off>` | Predeterminado: cada función utiliza su voz cercana debajo de su nota superior. |
| `<fifth=omit>` / `<fifth=keep>` | La voz inteligente puede eliminar la quinta justa o mantenerla |
| `<doubling=omit>` / `<doubling=allow>` | No se permiten clases repetidas de tono musical en voces interiores/dobles. |
| `<third=omit>` | Voz de acordes de potencia |
| `<temperament=just>` | Ajuste de reproducción: `equal` (predeterminado), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti`. |
| `<concert-pitch=415>` | A4 en Hz, 380–480 (predeterminado 440) |

Sin estas etiquetas de tono, la voz completa mantiene los acordes completos. Una vez que escriba uno de ellos, escriba tanto `fifth` como `doubling` para que el resultado sea explícito.

<a id="13-typed-and-displayed-forms"></a>

## 13. Formas de entrada y de visualización

El editor muestra algunas marcas como símbolos combinados. Ambas grafías significan lo mismo y los archivos pueden usar cualquiera de ellas.

| mecanografiado | Mostrado |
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

Una alteración se almacena como un trazo combinado en la posición accidental, independientemente del orden en que se haya escrito: `4#9`, `49#` y `4̇#` se convierten en `4̸̇`; `3b9` se convierte en `3̶̇`. Para buscar sostenidos o bemoles en un archivo guardado, busque el trazo (U+ 0338 sostenido, U+ 0336 bemol). El texto pegado en formato Unicode compuesto, como `ḃ` o `ḅ`, se lee como `b` con el punto de octava combinado.

<a id="14-retired-spellings"></a>

## 14. Notación obsoleta

Estas formas más antiguas no son gramática; no los escribas. El editor los convierte una vez cuando se abre un archivo antiguo.

| viejo | Actual |
| --- | --- |
| `<title="…">`, `<composer="…">` | `# Title`, `### Composer` |
| `<tab> … </tab>` | `<tb:g1> …` |
| `<C:s1>`, `<L>`, `<s1-ly>` | `<ch:s1>`, `<ly>`, `<ly:s1>` |
| `</+8>`, `</-8>` | `<+0>` |
| `**…**`, `***…***` | `{ac}`, `{st}` antes de cada nota (las estrellas antiguas se eliminan con un aviso) |
| `:\|x3`, `:\|×3` | `:\|*3` (el formato antiguo todavía se reproduce pero no se reescribe) |
| Líneas de comentarios `#` | líneas de texto plano |

<a id="15-writing-a-correct-script"></a>

## 15. Cómo escribir un script correcto

Esta sección recopila los errores que las personas y los asistentes del AI cometen con mayor frecuencia, con la regla que los evita.

### ¿En qué octava está un número?

Los números simples `1` – `7` se encuentran en una octava: comienza en la nota tónica de la tonalidad musical en o por encima del medio C ( C4 ) y permanece por debajo de C5. `8` y `9` después de un número lo mueven hacia abajo o hacia arriba una octava; nunca son grados de escala.

| tonalidad | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| A menor (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Ningún pentagrama musical cambia el registro por usted: `1` en `<b>` o `<lh>` tiene el mismo tono musical que `1` en `<s>`. Escribe el bajo y la mano izquierda con `8` o `88`. Rangos típicos, en tonalidad: números C: soprano `1` – `59` ( C4 – G5 ), alto `58` – `29` ( G3 – D5 ), tenor `18` – `5` ( C3 – G4 ), bajo `388` – `1` (E2 – C4); piano mano izquierda sobre `188` – `1` (C2 – C4). Los símbolos de acordes escritos en un pentagrama musical ( `[C]`, `[Am]` ) suenan alrededor del C medio de cada pentagrama musical, por lo que la mano izquierda o el bajo se escriben con números.

### Contando una medida

Cuente cada compás en negras. Debe ser igual al tipo de compás: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8. = 4½, 12/8 = 6. Sólo el anacrusis `<m0>` es más corto.

| medir en 4/4 | contar |  |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | correcto |
| `3- 2 1-` | 2 + 1 + 2 = 5 | un latido demasiados |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | correcto |

En 6/8, un tiempo es un cuarto punteado: `1' 2'`, `1_2_3_ 4_5_6_` y `1--` son compases completos.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Letras que encajan

En cada compás, las sílabas más `_` y `*` deben igualar las notas de ese compás; silencios y la segunda nota de una nota ligada no ocupa sílaba. Mantenga las líneas de compás de la música en la fila de letras. El coreano, el japonés y el chino toman un carácter por nota, separados por espacios.

### Terminaciones

`|>` marca sólo el inicio del primer final, que cierra con `:|`. El segundo final comienza justo después de ese signo de repetición y no tiene marca de apertura: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Sólo un segundo final de más de un compás necesita `>|` (o `>||`) en su final. Una nota vinculada al segundo final (`~` en su primera nota) continúa la nota anterior a `|>`.

### Guitarra

Una fila TAB es toda la parte de la guitarra: imprime notación y TAB y suena. No vuelvas a escribir los mismos acordes en una línea de pentagrama musical `<g>`, o la guitarra los tocará dos veces. En cierta forma, `-` es una cuerda que no se toca y `x` es un golpe de percusión apagado: un acorde abierto D es `{--0232}`, no `{xx0232}`.

### Una breve lista de verificación

1. Una línea de ajustes con tempo, tipo de compás y tonalidad; Tonalidad menor final en `m`.
2. Cada línea musical comienza con su etiqueta de pentagrama musical; `<p>`, `<guitar>` y `<drum>` son independientes en su línea.
3. Cada compás de cada pentagrama musical se suma al compás, y todos los pentagramas musicales de un sistema tienen el mismo número de compases.
4. El bajo y la mano izquierda utilizan `8` o `88`; Las voces mantienen su orden y alcance.
5. En tonalidad menor, `3b`, `6b` y `7b` para la menor natural; `7` sólo para el tono principal.
6. Las letras se ajustan a las notas compás a compás.
7. Nada de la sección 14.

---

Gramática TonalScript © 2026 el proyecto TonalScript. Este documento tiene la licencia [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Puedes compartirlo y adaptarlo, también comercialmente, con atribución. Los nombres "TonalScript" y "TonalPad" no tienen licencia.
