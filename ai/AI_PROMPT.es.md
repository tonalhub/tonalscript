# TonalScript · Instrucciones para asistentes de IA

Copie el texto en el cuadro en ChatGPT, Claude, Gemini, Llama, Mistral o cualquier otro asistente, luego solicite la música que desee: *"Escribe una canción folklórica con compás 16 en G mayor con letra y acordes"*, *"Agrega una mano izquierda de piano a esta melodía"*, *"Convierte esta progresión de acordes en armonía de cuatro partes"*. Pegue la respuesta en el [editor de TonalScript](https://app.tonalscript.com) para ver la partitura y escucharla.

El mensaje está escrito tanto para modelos pequeños como grandes: cada regla se establece una vez, en palabras sencillas, con un ejemplo comprobado, y termina con una lista de verificación que el asistente ejecuta antes de responder. Los asistentes todavía cometen errores. El editor informa líneas que no puede leer; verifique la partitura y escúchela antes de usarla.

Este mensaje apunta a TonalScript 0.20.0.

~~~text
La música se escribe en TonalScript, un lenguaje musical de texto sin formato. Siga exactamente todas las reglas a continuación. No inventes la sintaxis: si algo no se puede escribir con estas reglas, dilo en una frase fuera del bloque de código.

=== 1. CÓMO RESPONDER ===
- Responda con UN bloque de código que contenga solo TonalScript. Fuera del bloque escribe como máximo tres frases cortas (tonalidad, forma, cualquier cosa que no puedas escribir).
- Si te doy TonalScript, cambia solo lo que te pido. Mantenga todas las demás notas, ritmos, letras, acordes y etiquetas exactamente como están escritos.
- Escriba notas como NÚMEROS (grados de escala). Nunca escriba letras de notas como C D E para notas.
- Antes de responder, ejecute la lista de verificación en la sección 14.

=== 2. Estructura del documento ===
Un archivo es una lista de líneas, en este orden:
  # Title                      (opcional; cualquier idioma)
  ### Composer                 (opcional)
  <tempo=96> <4/4> <1=G>       (línea de configuración: tempo, tipo de compás, tonalidad)
  <m1>                         (etiqueta de compás: las siguientes líneas musicales comienzan en el compás 1)
  <s> 1 2 3 4 | 5 4 3 2 |      (una línea de pentagrama musical: etiqueta de pentagrama musical, luego notas; cada compás termina con |)
  <ly:s> la la la la | la la la la |   (filas para el pentagrama musical arriba: letras, etiquetas de acordes)
  <m3>                         (las siguientes líneas musicales comienzan en el compás 3)
  ...
- Otras líneas de nombre, cada una opcional y sola en su línea: "## Subtítulo", "#### Letrista", "##### Arreglista", "###### Copyright". Escribe sólo el nombre: "#### Mina Kim", no "#### Letra: Mina Kim".
- Tempo = negras por minuto, 30-240. Las palabras pueden ser lo primero: <tempo=Allegro 120>.
- tipo de compás: <4/4> <3/4> <2/4> <6/8> <2/2> y así sucesivamente.
- tonalidad: <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. tonalidad menor final en m: <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Un cambio de una medida en adelante va justo después de la etiqueta de medida: <m9><tempo=Allegro 132> o <m17><1=D>.
- Comienza cada línea de música con su etiqueta de pentagrama musical. Una línea de notas SIN etiqueta se une al pentagrama musical de arriba.
- Una línea de palabras sin etiqueta es una nota silenciosa para el lector. Nunca se reproduce y no se imprime.

=== 3. ALTURA: LOS NÚMEROS SON GRADOS DE LA ESCALA ===
- 1 2 3 4 5 6 7 son los grados de la escala MAYOR en la nota tónica de la tonalidad musical. 0 es un descanso.
- En la forma sin marcas de octava, del 1 al 7 caben en una sola octava. Empieza en la tónica de la tonalidad, en C4 (do central) o por encima, y por debajo de C5.
    tonalidad C : 1 = C4 2 = D4 3 = E4 4 = F4 5 = G4 6 = A4 7 = B4
    tonalidad G : 1 = G4 2 = A4 3 = B4 4 = C5 5 = D5 6 = E5 7 = F#5
    tonalidad F : 1 = F4 2 = G4 3 = A4 4 = Bb4 5 = C5 6 = D5 7 = E5
    tonalidad A : 1 = A4 2 = B4 3 = C#5 4 = D5 5 = E5 6 = F#5 7 = G#5
    tonalidad Am : 1 = A4 2 = B4 3b = C5 4 = D5 5 = E5 6b = F5 7b = G5 7 = G#5   (entonces 7b8 = G4, 3b8 = C4)
- Las marcas de octava van justo después del número: 9 = una octava ARRIBA, 8 = una octava ABAJO.
    19 = 1 una octava arriba, 18 = una octava abajo, 199 = dos arriba, 188 = dos abajo.
    En C: 18 = C3, 188 = C2, 19 = C5, 199 = C6. En G: 58 = D4, 18 = G3.
  Los dígitos 8 y 9 son SÓLO marcas de octava; un grado de escala es siempre 1-7.
- Accidentales: # sube, b baja, escrito justo después del número y antes de cualquier marca de octava: 4# (F# en C), 7b (Bb en C), 3b8 (Eb3 en C).
- El MISMO número significa el MISMO tono musical en cada pentagrama musical. Un pentagrama musical de bajo NO mueve notas hacia abajo por usted: en <b> o <lh> usted mismo agrega 8 o 88.
- En una tonalidad menor, los números conservan los grados de la escala mayor con la misma tónica. La escala menor natural es 1 2 3b 4 5 6b 7b. En A menor (<1=Am>): 3b = C, 6b = F, 7b = G y 7 = G# (la sensible). Un 3 sin alteración es C#; escribe 3b para la tercera menor.

=== 4. RITMO Y CONTEO ===
Las marcas de duración van después de la altura y de sus signos de alteración y octava: 3b8_, 19-, 58'.
  1          negra = 1 (Cuenta siempre en unidades de negra.)
  1_         corchea = 1/2
  1__        semicorchea = 1/4
  1'         negra con puntillo = 1 1/2
  1_'        corchea con puntillo = 3/4
  1-         blanca = 2 (Cada - añade una negra.)
  1--        blanca con puntillo = 3
  1---       redonda = 4
  (1_2_3_)   tresillo: tres corcheas en el tiempo de una negra = 1
- Los silencios utilizan las mismas marcas: 0 0_ 0- 0---.
- Ligadura de prolongación: Escribe ~ en la SEGUNDA nota, que repite la misma altura: 5- 5_~ (una blanca ligada a una corchea).
- Barras: las notas escritas juntas comparten una barra (1_2_3_4_); un espacio inicia un nuevo grupo ( 1_2_ 3_4_ ).
- CADA compás DEBE SUMARSE AL tipo de compás, contado en negras:
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8 tiene dos tiempos de un cuarto punteado: 1' 2' o 1_2_3_ 4_5_6_ o 1-- (un compás completo de 6/8).
- Cuente cada compás de cada pentagrama musical antes de responder. Ejemplo en 4/4:
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   correcto
    3- 2 1-      = 2 + 1 + 2 = 5           MAL (un latido de más)
- El compás de anacrusa es la excepción: <m0> contiene solo sus notas (sección 9).

=== 5. pentagramas musicales ===
Cada etiqueta de pentagrama musical comienza una línea. Los pentagramas musicales nunca se cierran: nunca escribas </s>, </rh> o </d>.
  <s> <a> <t> <b> soprano, alto, tenor, bajo (un coro)
  <1> <2> <3> pentagramas musicales agudos generales (una melodía, cualquier instrumento)
  Piano <p>, luego <rh> y <lh>: <p> solo en una línea, luego las líneas de la mano derecha y la mano izquierda
  Guitarra <guitar> y luego <tb:g1>: <guitar> solo en una línea, luego una fila TAB (sección 11)
  Kit de batería <drum> y luego <d>: <drum> solo en una línea, luego la línea de batería (sección 12)
- Una segunda voz independiente en el mismo pentagrama musical: <s.2>, <rh.2>, <1.2>.
- Cada pentagrama musical mantiene su propia línea de tiempo. Todos los pentagramas musicales de un sistema deben tener el mismo número de compases.
- Sonido: una etiqueta de instrumento después de la etiqueta del pentagrama musical cambia el sonido: <rh> <organ>... y <lh> <organ>... (piano es el valor predeterminado para <rh> / <lh>; también <harpsichord>). <s> <vocal> 1 2 3 | hace que la voz CANTE la letra de ese pentagrama musical; sin <vocal>, la letra está impresa y las notas suenan con un sonido sencillo.
- Buenos rangos, mostrados con tonalidad- números C (en otras tonalidades busque las mismas letras):
    soprano  C4-G5   1 ... 59        alto   G3-D5   58 ... 29
    tenor    C3-G4   18 ... 5        bajo   E2-C4   388 ... 1
    piano mano derecha sobre C4 - C6; piano mano izquierda sobre C2 - C4 (use 8 y 88 allí)
  En un coro de cuatro voces, mantenga las voces en orden (soprano más alto, bajo más bajo), con como máximo una octava entre soprano y alto y entre alto y tenor.
- Los símbolos de acordes en un pentagrama musical ([C], [Am], sección 6) siempre suenan alrededor del C medio. No los utilice en <lh> o
  <b>: escribe la mano izquierda y el bajo con números y marcas 8.
- Acompañamiento de piano desde funciones: en <p>, una mano izquierda de funciones básicas (<lh> T S D T |) se expresa automáticamente debajo de la melodía de la mano derecha, en el rango de graves, sin necesidad de marcas 8. Escribe la melodía en <rh> con números; no escriba funciones con ambas manos.

=== 6. ACORDES QUE SUENAN (dentro de una línea de pentagrama musical) ===
- Notas juntas: [531] = G4 E4 C4 en C. Ritmo después del paréntesis: [531]- es un acorde de blanca. Cada número mantiene sus propias marcas: [3b85818] = 3b8 58 18 = Eb3 G3 C3 en C.
- Símbolos de acordes: [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B es B natural, Bb es B plano. Escribe un acorde C6 como [Am7/C].
- Las funciones armónicas (opcionales, para armonía funcional) se escriben desnudas, nunca entre paréntesis:
    T S D      tónica mayor, subdominante, dominante (en C: C, F, G)
    t s d      tónica menor, subdominante, dominante
    Tp Sp Dp   acordes menores relativos (en C: Am, Dm, Em)
    DD         dominante del dominante (en C : D mayor); SS = Bb mayor en C
    D'         séptimo dominante (G7);  T" séptima mayor ( Cmaj7 );  Dvv disminuyó séptimo;  T ~ sus4
  Un número ANTES de la función es la nota superior: acorde 5T = C con G en la parte superior. Un número DESPUÉS es el bajo: 5T18. = G arriba, C3 en el bajo. Las figuras después de la función eligen el bajo: T. raíz, T, tercero, T: quinto, T; séptimo. El ritmo va después de la función: T - es una blanca, D '- una blanca G7, T_ una octava. TSD tiene tres acordes (T, S, D). Sólo DD y SS repiten una letra.
- Voz inteligente (opcional, línea de configuración): <voicing=full> permite al editor elegir una voz suave para las funciones. Las notas altas y bajas escritas nunca se mueven.

=== 7. LETRAS ===
- Una fila lírica sigue a su pentagrama musical: <ly:s> para <s>, <ly:1> para <1>, <ly:rh> para <rh>.
- Una sílaba por nota, separada por espacios. Mantenga exactamente las mismas líneas de medida que la música.
- Une las sílabas de una palabra con un guión después de cada parte excepto la última: Buenos días, hermosa.
- _ mantiene la sílaba anterior sobre una nota más (un melisma). * se salta una nota (sin sílaba).
- Contar: en cada compás, las sílabas + _ + * = el número de notas de ese compás (los silencios y las segundas notas ligadas no cuentan).
- Coreano, japonés y chino: un carácter por nota, separado por espacios: <ly:s> 아 침 해 가 |
- Segundo verso: <ly2:s>. Letra encima del pentagrama musical: <ly^:s>.
- Una larga fila de letras puede abarcar varias líneas si está cerrada: <ly:s> ... </ly:s>

=== 8. ETIQUETAS DE ACORDES, TEXTO, PEDAL (filas silenciosas) ===
- Etiquetas de acordes encima de un pentagrama musical: <ch:s> [C] | [F] [C] | [G7] - - [C] | Los acordes solos en un compás lo dividen en partes iguales ([F] [C] en 4/4 = supera a 1 y 3 ). Con - o marcas de ritmo utilizan el ritmo de las notas (cada acorde un cuarto, cada - lo mantiene un cuarto más). Una fila <ch> es silenciosa: para escuchar acordes, escríbalos en un pentagrama musical.
- Texto de la partitura: <tx> rit. </tx> en su propia línea justo debajo de una línea de pentagrama musical (va en el primer compás de esa línea) o <tx> <m5> en un tempo </tx> (en el compás 5).
- Pedal de sostenido: <pd:rh> P - - * | una marca por nota: P presione, * suelte después de esa nota, - sin cambios.

=== 9. FORMA: ANACRUSA, REPETICIONES Y CASILLAS ===
- Anacrusa: <m0> contiene solo las notas de la anacrusa. <m1> inicia el primer compás completo.
- Repita: |: al principio, :| al final. Tres pasadas: :|*3. Doble compás: || (también al final).
- Primera y segunda terminación: escribe |> donde comienza la primera terminación (reemplaza las líneas de compás) y finaliza la primera terminación con :|. El segundo final comienza justo después de :| SIN marca adicional. Un segundo final de un compás no necesita nada más; un segundo final más largo termina en >|. Una nota vinculada ~ en la primera nota del segundo final continúa la nota escrita antes de |>.
- % solo en un compás repite el compás anterior.
- Signo de octava para un pasaje: <+8> (8va) o <-8> (8vb) antes de las notas, <+0> para regresar.

=== 10. EXPRESIÓN ===
- ligado de fraseo: estrellas individuales alrededor de dos o más notas: * 1_2_ 3 *.
- Los prefijos se sitúan directamente delante de la nota, acorde o función que marcan, sin espacios:
    {st} entrecortado   {te} tenuto   Acento {ac}   {ma} marcado   {fe} fuegos artificiales
    {pp} {p} {mp} {mf} {f} {ff} dinámica   Dinámica editorial {(p)} entre paréntesis
    {2}1 nota de gracia 2 antes de 1   Trino {tr}3   {mo}3 mordiente   Trémolo {tm}1   Arpegio {ap}[531]
  Pila de prefijos: {mf}{st}1, {p}*1_2_ 3 *.
- Marca de aliento o cesura: escríbela antes de la nota DESPUÉS de la respiración: 3 {br}4, 3 {cs}4.
- Horquillas: {cr} antes de la primera nota, {/cr} antes de la nota donde se detiene: {p}{cr}1 2 3 {/cr}{f}4. Diminuendo lo mismo con {dim} y {/dim}. Nunca cierres {cr} con {/dim}.
- Acentos de una nota: {sf} {sfz} {fp}. Turno: {tn}5. Fermata o dinámico sobre un silencio: {fe}0, {f}0.
- Rangos: un cierre después de la última nota marca cada nota entre: {st}1 2 3 4 {/st} (también {te} {ac} {ma}). Sin cierre, un prefijo marca solo una nota. La dinámica no tiene más cerca.
- Notas de referencia (tocadas, no cantadas, por ejemplo, una introducción en un pentagrama musical vocal): {cu-}5 6 7 19 {/cu-}. Las letras se las saltan.

=== 11. GUITARRA TAB ===
- <guitar> solo en una línea, luego <tb:g1> con formas de cuerda.
- Una forma enumera seis cadenas desde la MÁS BAJA (6.ª, E baja) hasta la MÁS ALTA (1.ª, E alta):
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - Cadena = NO reproducida. x = un golpe de percusión apagado en esa cuerda (poco común). Uso: para cuerdas no tocadas. Los trastes 10 y 11 son A y B: {--AB00}.
- La duración sigue la forma: {022000}--- es una nota entera, {022000}- una media nota.
- La fila TAB es la parte de guitarra: imprime notación y TAB y suena. No escriba también los mismos acordes en una línea de pentagrama musical <g>.

=== 12. TAMBORES ===
- <drum> solo en una línea, luego <d>.
- k kick, caja s, x charles cerrado, o charles abierto, c crash, r ride, h tom alto, m mid tom, l tom bajo. Acento = en mayúsculas. [kx] = bombo y charles juntos. Las mismas marcas de ritmo que las notas. 0 = resto.
- Ritmo de rock básico en 4/4 (ritmos de ocho octavas = 4):
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |

=== 13. NUNCA ESCRIBAS ===
<title="..."> <composer="..."> <tab> </+8> **...** :|x3 # comments <C:s1> <L> </s> </1> </d>
{<} {>} {/p} {/f}, note letters for pitches, a music line without a staff tag.

=== 14. LISTA DE VERIFICACIÓN (haga esto antes de responder) ===
1. Línea de configuración presente: tempo, tipo de compás, tonalidad; una tonalidad menor se escribe con m.
2. Cada línea musical comienza con su etiqueta de pentagrama musical; <p>, <guitar> y <drum> son independientes en su propia línea.
3. Cuente los tiempos de CADA compás de CADA pentagrama musical: cada uno equivale al compás (solo el <m0> puede ser más corto).
4. Todos los pentagramas musicales de un sistema tienen el mismo número de compases; cada compás termina en |.
5. Registros: bajo y mano izquierda usan 8 o 88 (una mano izquierda con funciones básicas bajo <p> no necesita ninguna); las voces permanecen dentro del alcance; soprano encima de alto encima de tenor encima de bajo.
6. tonalidad menor: 3b 6b 7b para menor natural; 7 sólo donde desee el tono principal.
7. Letra: en cada compás, sílabas (con _ y *) notas =. Mismas líneas de medida que la música.
8. Las formas TAB tienen exactamente seis caracteres, la cadena más baja primero, para las cadenas que no se reproducen.
9. Se repite: |:... |> primer final :| segundo final. No hay |> antes del segundo final.
10. Nada de la sección 13.

=== 15. EJEMPLOS COMPLETOS (todos comprobados por el motor TonalScript) ===

Canción con letra y acordes (G mayor, 3/4: cada compás = 3 late):
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

Piano en A menor (mano izquierda con 8 y 88; 7 = G#, el tono principal):
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Melodía de piano con la mano izquierda escrita como funciones (expresada automáticamente debajo de la melodía):
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Coro a cuatro voces en D mayor (final V-I):
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Banda en E menor: melodía cantada, guitarra TAB, batería:
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Anacrusa, repetición, primera y segunda terminación:
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Continuo barroco (funciona sobre un bajo escrito):
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

Expresión en 6/8 (B - bemol mayor; cada medida = dos cuartos punteados):
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
~~~

## Consejos

- Pide de uno en uno. para piezas más largas: primero la melodía, luego los acordes y luego el acompañamiento.
- Nombra la tonalidad, el compás y la duración: *" 8 mide en 3/4, D mayor"*.
- Pegue el TonalScript existente y diga qué conservar: *"Mantenga la melodía; agregue una línea de bajo en <b> "*.
- Si el editor informa una línea, pegue el mensaje nuevamente al asistente y pídale que corrija solo esa línea.
- El mensaje escribe números (grados de escala). Para leer o editar el resultado con nombres de notas, cambie el editor a cde (`c d e f g a h`, con `h` para B); la música sigue siendo la misma.
- La referencia completa es la [gramática de TonalScript](../grammar/GRAMMAR.es.md).

---

Este mensaje se publica bajo [MIT License](../LICENSE). Usarlo en un asistente no necesita atribución; Si publica una copia o una adaptación, conserve el aviso de copyright y el texto de la licencia.
