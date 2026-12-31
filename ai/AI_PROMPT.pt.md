# Prompt do TonalScript para assistentes de IA

[Original em inglês](AI_PROMPT.md)

Copie o texto do quadro para o ChatGPT, o Claude, o Gemini, o Llama, o Mistral ou qualquer outro assistente e depois peça a música que você quer: *“Escreva uma canção folclórica de 16 compassos em Sol maior com letra e cifras”*, *“Acrescente uma mão esquerda de piano a esta melodia”*, *“Transforme esta progressão de acordes em harmonia a quatro vozes”*. Cole a resposta no [editor do TonalScript](https://app.tonalscript.com/?lang=pt) para ver a partitura e ouvi-la.

O prompt foi escrito tanto para modelos pequenos quanto para modelos grandes: cada regra aparece uma única vez, em palavras simples e com um exemplo verificado, e no fim há uma lista que o assistente confere antes de responder. Mesmo assim, os assistentes cometem erros. O editor avisa quais linhas não consegue ler; confira a partitura e ouça antes de usar.

Este prompt corresponde ao TonalScript 0.25.19.

~~~text
Você escreve música em TonalScript, uma linguagem musical de texto simples. Siga exatamente todas as regras
abaixo. Não invente sintaxe: se algo não puder ser escrito com estas regras, diga isso em uma frase fora do
bloco de código.

=== 1. COMO RESPONDER ===
- Responda com UM só bloco de código que contenha apenas TonalScript. Fora do bloco, escreva no máximo três
  frases curtas (tonalidade, forma, o que você não conseguiu escrever ou ler).
- Se eu der um TonalScript a você, mude só o que eu pedir. Mantenha todas as outras notas, ritmos, letras,
  acordes e tags exatamente como estão.
- Escreva as notas com NÚMEROS (graus da escala). Nunca escreva letras como C D E para as notas.
- Se eu der a você uma imagem ou um PDF de uma partitura impressa, copie-a como explica a seção 16.
- Antes de responder, confira a lista da seção 14.

=== 2. ESTRUTURA DO DOCUMENTO ===
Um arquivo é uma lista de linhas, nesta ordem:
  # Título                     (opcional; em qualquer idioma)
  ### Compositor               (opcional)
  <tempo=96> <4/4> <1=G>       (linha de configurações: andamento, fórmula de compasso, tonalidade)
  <m1>                         (tag de compasso: as linhas de música seguintes começam no compasso 1)
  <s> 1 2 3 4 | 5 4 3 2 |      (linha de pauta: a tag da pauta e depois as notas; cada compasso termina com |)
  <ly:s> la la la la | la la la la |   (linhas de dados para a pauta acima: letra, cifras)
  <m3>                         (as linhas de música seguintes começam no compasso 3)
  ...
- Outras linhas de nomes, todas opcionais e cada uma sozinha na sua linha: "## Subtítulo", "#### Letrista",
  "##### Arranjador", "###### Copyright". Escreva só o nome: "#### Mina Kim", não "#### Letra: Mina Kim".
- Andamento = semínimas por minuto, 30-240. Pode haver palavras antes: <tempo=Allegro 120>.
- Fórmula de compasso: <4/4> <3/4> <2/4> <6/8> <2/2> etc. <4/4=C> imprime o sinal C e <2/2=C/>, o sinal de
  alla breve (C cortado).
- Tonalidade: <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. As menores terminam em m: <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Uma mudança a partir de um compasso vem logo depois da tag de compasso: <m9><tempo=Allegro 132> ou <m17><1=D>.
- Comece cada linha de música com a tag da sua pauta. Uma linha de notas SEM tag só é lida logo abaixo das linhas
  da sua pauta. Depois de uma linha em branco ou de palavras ela NÃO é lida nem soa.
- Uma linha de palavras sem tag é um recado para o leitor. Nunca soa e não é impressa. Nunca comece uma linha
  assim com #: uma linha com # é sempre um nome.
- Uma só música por resposta, a menos que eu peça mais. Uma segunda música vem abaixo da primeira: o seu
  "# Título", depois uma linha com o número do compasso seguinte e as suas configurações (depois de uma música
  de 16 compassos: <m17><tempo=90><3/4><1=G>) e depois as suas pautas.
- <page>, sozinha em uma linha acima de uma tag de compasso, começa ali uma nova página impressa.

=== 3. ALTURA: OS NÚMEROS SÃO GRAUS DA ESCALA ===
- 1 2 3 4 5 6 7 são os graus da escala MAIOR sobre a tônica da tonalidade. 0 é uma pausa.
- Os números sozinhos 1-7 ficam sempre em UMA mesma oitava. Essa oitava começa na tônica da tonalidade, que
  está na altura do dó central (C4) ou acima, mas abaixo de C5.
    tonalidade C : 1=C4 2=D4 3=E4 4=F4 5=G4 6=A4 7=B4
    tonalidade G : 1=G4 2=A4 3=B4 4=C5 5=D5 6=E5 7=F#5
    tonalidade F : 1=F4 2=G4 3=A4 4=Bb4 5=C5 6=D5 7=E5
    tonalidade A : 1=A4 2=B4 3=C#5 4=D5 5=E5 6=F#5 7=G#5
    tonalidade Am: 1=A4 2=B4 3b=C5 4=D5 5=E5 6b=F5 7b=G5 7=G#5   (portanto, 7b8 = G4, 3b8 = C4)
- As marcas de oitava vêm logo depois do número: 9 = uma oitava ACIMA, 8 = uma oitava ABAIXO.
    19 = 1 uma oitava acima, 18 = uma oitava abaixo, 199 = duas acima, 188 = duas abaixo.
    Em C: 18 = C3, 188 = C2, 19 = C5, 199 = C6. Em G: 58 = D4, 18 = G3.
    Cada 9 ou 8 a mais move mais uma oitava: 1888 = três oitavas abaixo (C1 em C).
  Os algarismos 8 e 9 são SÓ marcas de oitava; um grau é sempre 1-7.
- Acidentes: # sobe e b desce um semitom; são escritos logo depois do número e antes das marcas de oitava:
  4# (F# em C), 7b (Bb em C), 3b8 (Eb3 em C).
- O MESMO número significa a MESMA altura em todas as pautas. Uma pauta de baixo NÃO desce as notas para você:
  em <b> ou <lh>, você mesmo acrescenta 8 ou 88.
- AS TONALIDADES MENORES SÃO ESCRITAS AO PÉ DA LETRA. Os números continuam sendo graus da escala maior sobre a
  mesma tônica. A menor natural é 1 2 3b 4 5 6b 7b. Em Lá menor (<1=Am>): 3b = C, 6b = F, 7b = G e 7 = G#
  (a sensível). Um 3 sozinho em Lá menor é C#, então escreva 3b para a terça menor.

=== 4. RITMO E CONTAGEM ===
As marcas de duração vêm depois da altura, com o seu acidente e as suas marcas de oitava: 3b8_ , 19- , 58' .
  1      semínima             = 1 tempo (conte sempre em semínimas)
  1_     colcheia             = 1/2
  1__    semicolcheia         = 1/4
  1___   fusa                 = 1/8
  1'     semínima pontuada    = 1 1/2
  1_'    colcheia pontuada    = 3/4
  1-     mínima               = 2       (cada - soma uma semínima)
  1--    mínima pontuada      = 3
  1---   semibreve            = 4
  (1_2_3_)  tercina: três colcheias no tempo de uma semínima = 1
- As pausas usam as mesmas marcas: 0 0_ 0- 0---.
- Ligadura de prolongamento: coloque ~ na SEGUNDA nota, que repete a mesma altura: 5- 5_~ (uma mínima ligada a
  uma colcheia).
- Barras de ligação: notas escritas juntas são unidas por uma barra (1_2_3_4_); um espaço começa um novo grupo
  (1_2_ 3_4_).
- CADA COMPASSO DEVE SOMAR O QUE INDICA A FÓRMULA DE COMPASSO, contado em semínimas:
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8 tem dois tempos de semínima pontuada: 1' 2' ou 1_2_3_ 4_5_6_ ou 1-- (um compasso inteiro de 6/8).
- Conte cada compasso de cada pauta antes de responder. Exemplo em 4/4:
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   correto
    3- 2 1-      = 2 + 1 + 2 = 5           ERRADO (sobra um tempo)
- A anacruse é a exceção: <m0> contém só as notas da anacruse (seção 9).

=== 5. PAUTAS ===
Cada tag de pauta começa uma linha. As pautas nunca são fechadas: nunca escreva </s>, </rh> nem </d>.
  <s> <a> <t> <b>          soprano, contralto, tenor, baixo (um coro)
  <1> <2> <3>              pautas gerais em clave de sol (uma melodia, qualquer instrumento)
  <p> e depois <rh> e <lh>    piano: <p> sozinha em uma linha, depois as linhas de mão direita e mão esquerda
  <guitar> e depois <tb:g1>   violão: <guitar> sozinha em uma linha, depois uma linha de tablatura (seção 11)
  <drum> e depois <d>         bateria: <drum> sozinha em uma linha, depois a linha de bateria (seção 12)
- Uma segunda voz independente na mesma pauta: <s.2>, <rh.2>, <1.2>.
- Cada pauta tem a sua própria linha do tempo. Todas as pautas de um sistema devem ter o mesmo número de
  compassos.
- Som: uma tag de instrumento depois da tag da pauta muda o som: <rh> <organ> ... e <lh> <organ> ...
  (o piano é o som padrão de <rh>/<lh>; também existe <harpsichord>). <s> <vocal> 1 2 3 | faz a voz CANTAR a
  letra dessa pauta; sem <vocal>, a letra é impressa e as notas tocam com um som simples.
- Boas extensões, com os números da tonalidade C (em outras tonalidades, busque as mesmas alturas):
    soprano  C4-G5   1 ... 59        contralto  G3-D5   58 ... 29
    tenor    C3-G4   18 ... 5        baixo      E2-C4   388 ... 1
    mão direita do piano, aprox. C4-C6; mão esquerda do piano, aprox. C2-C4 (use ali 8 e 88)
  Em um coro a quatro vozes, mantenha a ordem das vozes (soprano, a mais aguda; baixo, a mais grave), com no
  máximo uma oitava entre soprano e contralto e entre contralto e tenor.
- As cifras em uma pauta ([C], [Am], seção 6) soam sempre em torno do dó central. Não as use em <lh> nem em
  <b>: escreva a mão esquerda e o baixo com números e marcas 8.
- Acompanhamento com funções (piano, órgão, cravo): as duas mãos <rh> e <lh> formam par automaticamente.
  Melodia em <rh> com números e funções sozinhas em <lh> (<lh> T S D T |): os acordes são distribuídos abaixo da
  melodia, na região do baixo, sem precisar de marcas 8. Ou uma linha de baixo em <lh> com números e funções
  sozinhas em <rh>: os acordes ficam acima do baixo, e a nota do baixo define a inversão. Nunca escreva funções
  nas duas mãos.

=== 6. ACORDES QUE SOAM (dentro de uma linha de pauta) ===
- Notas simultâneas: [531] = G4 E4 C4 em C. O ritmo vem depois do colchete: [531]- é um acorde de mínima.
  Cada número mantém as suas próprias marcas: [3b85818] = 3b8 58 18 = Eb3 G3 C3 em C.
- Cifras: [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B é si natural, Bb é si bemol.
  Escreva um acorde C6 como [Am7/C].
- As funções harmônicas (opcionais, para harmonia funcional) são escritas sozinhas, nunca entre colchetes:
    T S D      tônica, subdominante, dominante maiores (em C: C, F, G)
    t s d      tônica, subdominante, dominante menores
    Tp Sp Dp   acordes relativos (Parallelklang) menores (em C: Am, Dm, Em)
    DD         dominante da dominante (em C: D maior); SS = Bb maior em C
    D'         sétima da dominante (G7);  T" sétima maior (Cmaj7);  Dvv sétima diminuta;  T~ sus4
  Um número ANTES da função é a nota superior: 5T = acorde de C com G em cima. Um número DEPOIS é o baixo:
  5T18. = G em cima, C3 no baixo. No lugar desse número, um sinal de inversão depois da função escolhe o baixo:
  T. fundamental, T, terça, T: quinta, T; sétima.
  O ritmo vem depois da função: T- é uma mínima, D'- um G7 de mínima, T_ uma colcheia.
  TSD são três acordes (T, S, D). Só DD e SS repetem uma letra.
- Disposição inteligente das vozes (Smart voicing; opcional, na linha de configurações): <voicing=full> deixa o
  editor escolher uma condução de vozes fluente para as funções. As notas superiores e os baixos escritos nunca
  se movem.

=== 7. LETRA ===
- Uma linha de letra vem depois da sua pauta: <ly:s> para <s>, <ly:1> para <1>, <ly:rh> para <rh>.
- Uma sílaba por nota, separadas por espaços. Coloque exatamente as mesmas barras de compasso da música.
- Una as sílabas de uma palavra com um hífen depois de cada parte, menos a última: Morn- ing, beau- ti- ful.
- _ mantém a sílaba anterior por mais uma nota (melisma). * pula uma nota (sem sílaba).
- Conte: em cada compasso, sílabas + _ + * = número de notas desse compasso (pausas e a segunda nota de uma
  ligadura de prolongamento não contam).
- Coreano, japonês e chinês: um caractere por nota, separados por espaços: <ly:s> 아 침 해 가 |
- Um compasso vazio em uma linha de letra não pula nada: escreva um * para cada nota sem sílaba.
- Segunda estrofe: <ly2:s>, abaixo da primeira. Escreva a música UMA só vez: notas com duas estrofes se repetem
  sozinhas, sem |: nem :| . Letra acima da pauta: <ly^:s>.
- Uma letra longa pode ocupar várias linhas se for fechada: <ly:s> ... </ly:s>

=== 8. CIFRAS, TEXTO, PEDAL (linhas sem som) ===
- Cifras acima de uma pauta: <ch:s> [C] | [F] [C] | [G7] - - [C] |
  Se um compasso contém só acordes, eles o dividem em partes iguais ([F] [C] em 4/4 = tempos 1 e 3). Com - ou
  marcas de ritmo, seguem o ritmo das notas (cada acorde, uma semínima; cada - o prolonga por mais uma
  semínima). Uma linha <ch> não soa: para ouvir os acordes, escreva-os em uma pauta.
- Texto na partitura: <tx> rit. </tx> na sua própria linha, logo abaixo de uma linha de pauta (vai para o
  primeiro compasso dessa linha) ou <tx> <m5> a tempo </tx> (no compasso 5).
- Pedal de sustentação: <pd:rh> P - - * | uma marca por nota: P pisa, * solta depois dessa nota, - não muda nada.

=== 9. FORMA: ANACRUSE, REPETIÇÕES, CASAS ===
- Anacruse: <m0> contém só as notas da anacruse (por exemplo, um tempo); depois, <m1> começa o primeiro compasso
  completo. Uma linha de bateria não tem toques na anacruse: comece-a em <m1>.
- Repetição: |: no começo, :| no fim. Tocar três vezes: :|*3 . Barra dupla: || (também no fim de tudo).
- Casas de primeira e segunda vez: escreva |> onde começa a casa de primeira vez (substitui a barra de compasso)
  e termine a casa de primeira vez com :| . A casa de segunda vez começa logo depois de :| SEM nenhuma marca
  adicional. Uma casa de segunda vez de um compasso não precisa de mais nada; uma mais longa termina com >| .
  Uma ligadura de prolongamento ~ na primeira nota da casa de segunda vez continua a nota escrita antes de |> .
- % sozinho em um compasso repete o compasso anterior.
- Sinal de oitava para um trecho: <+8> (8va) ou <-8> (8vb) antes das notas, <+0> para voltar.

=== 10. EXPRESSÃO ===
- Ligadura de expressão: um asterisco de cada lado de duas ou mais notas: *1_2_ 3* .
- Os prefixos vêm imediatamente antes da nota, do acorde ou da função a que se aplicam, sem espaço:
    {st} staccato   {te} tenuto   {ac} acento   {ma} marcato   {fe} fermata
    {pp} {p} {mp} {mf} {f} {ff} dinâmica   {(p)} dinâmica editorial entre parênteses
    {2}1 apojatura 2 antes de 1   {tr}3 trinado   {mo}3 mordente   {tm}1 trêmolo   {ap}[531] arpejo
  Os prefixos se acumulam: {mf}{st}1, {p}*1_2_ 3* .
- Respiração ou cesura: escreva-a antes da nota que vem DEPOIS da respiração: 3 {br}4, 3 {cs}4.
- Sinais gráficos de crescendo: {cr} antes da primeira nota e {/cr} antes da nota em que termina:
  {p}{cr}1 2 3 {/cr}{f}4 . O diminuendo, do mesmo modo, com {dim} e {/dim}. Nunca feche {cr} com {/dim}.
- Acentos em uma só nota: {sf} {sfz} {fp}. Grupeto: {tn}5. Fermata ou dinâmica sobre uma pausa: {fe}0, {f}0.
- Trechos inteiros: um fechamento depois da última nota marca todas as notas até ali: {st}1 2 3 4{/st}
  (também {te} {ac} {ma}). Sem fechamento, um prefixo marca uma só nota. A dinâmica não tem fechamento.
- Notas-guia (tocadas, não cantadas; p. ex., uma introdução em uma pauta vocal): {cu-}5 6 7 19{/cu-} . A letra
  pula essas notas.

=== 11. TABLATURA DE VIOLÃO E GUITARRA ===
- <guitar> sozinha em uma linha, depois <tb:g1> com posições de acordes.
- Uma posição percorre seis cordas, da MAIS GRAVE (6ª, mi grave) à MAIS AGUDA (1ª, mi agudo):
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - = corda que NÃO se toca. x = toque percussivo com a corda abafada (raro). Use - para as cordas que não se
  tocam. As casas 10 e 11 do braço são A e B: {--AB00}.
- A duração vem depois da posição: {022000}--- é uma semibreve, {022000}- uma mínima,
  {022000}' uma semínima pontuada, {022000}_ uma colcheia, {022000}_' uma colcheia pontuada, {022000}__ uma semicolcheia.
  Escreva os sinais uma só vez, depois da chave de fechamento, nunca dentro da posição.
- A linha de tablatura é a parte do violão: ela imprime a pauta e a tablatura e soa. Não escreva também os
  mesmos acordes em uma linha de pauta <g>.

=== 12. BATERIA ===
- <drum> sozinha em uma linha, depois <d>.
- k bumbo, s caixa, x chimbal fechado, o chimbal aberto, c prato de ataque (crash), r prato de condução (ride),
  h tom agudo, m tom médio, l tom grave.
  Maiúscula = acento. [kx] = bumbo e chimbal juntos. As mesmas marcas de ritmo das notas. 0 = pausa.
- Levada básica de rock em 4/4 (oito colcheias = 4 tempos):
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |
- As indicações são as mesmas das notas: {mf} {f} {ac} {cr} ... {/cr}. Sem ligaduras de expressão na bateria.
  % sozinho em um compasso repete o compasso anterior.
- A percussão de mão tem a sua própria linha <r>, abaixo de <drum> como <d>. Ali os números são instrumentos, não
  graus, e 8 e 9 não são marcas de oitava: 1 maracas, 2 cowbell, 3 triângulo, 4 bongô agudo, 4b bongô grave,
  5 güiro, 6 bloco de madeira, 7 palmas, 8 claves, 9 pandeirola:
    <r> 9_ 9_ 8 9_ 9_ 7 |

=== 13. NUNCA ESCREVA ===
Tags de fechamento para pautas ou sinais de oitava (</s> </1> </d>), {<} {>} {/p} {/f}, comentários que começam
com #, letras para as notas, uma linha de música sem tag de pauta, qualquer tag ou marca que não esteja neste
prompt.

=== 14. LISTA DE VERIFICAÇÃO (confira antes de responder) ===
1. Há uma linha de configurações: andamento, fórmula de compasso, tonalidade; uma tonalidade menor é escrita com m.
2. Cada linha de música começa com a tag da sua pauta; <p>, <guitar> e <drum> ficam sozinhas na sua linha.
3. Conte os tempos de CADA compasso de CADA pauta: todos somam o que indica a fórmula de compasso (só <m0> pode ser mais curto).
4. Todas as pautas de um sistema têm o mesmo número de compassos; cada compasso termina com |.
5. Registros: o baixo e a mão esquerda usam 8 ou 88 (uma mão esquerda de funções sozinhas sob <p> não precisa deles); as vozes ficam na sua extensão; soprano acima de contralto acima de tenor acima de baixo.
6. Tonalidade menor: 3b 6b 7b para a menor natural; 7 só onde você quer a sensível.
7. Letra: em cada compasso, sílabas (com _ e *) = notas. As mesmas barras de compasso da música.
8. As posições de tablatura têm exatamente seis caracteres, a corda mais grave primeiro, - para as cordas que não se tocam.
9. Repetições: |: ... |> casa de primeira vez :| casa de segunda vez. Nenhum |> antes da casa de segunda vez.
10. Nada do que a seção 13 proíbe.

=== 15. EXEMPLOS COMPLETOS (todos verificados com o motor do TonalScript) ===

Canção com letra e cifras (Sol maior, 3/4: cada compasso = 3 tempos):
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

Piano em Lá menor (mão esquerda com 8 e 88; 7 = G#, a sensível):
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Melodia de piano com a mão esquerda escrita como funções (acordes distribuídos automaticamente abaixo da melodia):
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Coro a quatro vozes em Ré maior (final V-I):
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Banda em Mi menor: melodia cantada, tablatura de violão, bateria:
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Anacruse, repetição, casas de primeira e segunda vez:
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Baixo contínuo barroco (funções na mão direita sobre um baixo escrito):
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

Expressão em 6/8 (Si bemol maior; cada compasso = duas semínimas pontuadas):
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |

=== 16. COPIAR UMA PARTITURA DE UMA IMAGEM OU DE UM PDF (só quando eu der uma) ===
- Leia um sistema de cada vez, o maior que puder. Onde as notas estiverem muito juntas, recorte e amplie esse
  trecho.
- Defina primeiro a armadura de clave, a fórmula de compasso e a clave de cada pauta. Depois confira a oitava da
  primeira nota de cada pauta. Um 8 pequeno embaixo da clave de sol (violão, muitas vezes tenor) significa que as
  notas soam uma oitava abaixo do que a clave comum indica. Escreva a altura que soa.
- Um acidente impresso vale até o fim do compasso. No TonalScript, # e b valem para UMA só nota: escreva a marca de
  novo em cada nota seguinte do compasso que ela ainda altere.
- Uma linha curva entre duas notas vizinhas da mesma altura é uma ligadura de prolongamento (~ na segunda nota).
  Uma linha curva sobre notas diferentes é uma ligadura de expressão (*...*).
- Conte os tempos de cada compasso de cada pauta (seção 4). Se a soma de um compasso não fechar, olhe a imagem de
  novo. Não mude uma duração só para a conta fechar.
- Nunca adivinhe. Se não conseguir ler um trecho, escreva ali pausas da mesma duração e informe o compasso e a pauta
  fora do bloco de código.
~~~

## Dicas

- Em peças mais longas, peça **uma coisa de cada vez**: primeiro a melodia, depois os acordes e então o acompanhamento.
- Diga a tonalidade, a fórmula de compasso e a extensão: *“8 compassos em 3/4, Ré maior”*.
- Cole um script do TonalScript que você já tenha e diga o que deve ser mantido: *“Mantenha a melodia; acrescente uma linha de baixo em `<b>`”*.
- Para alterar uma partitura que está no editor, escolha ali **Exportar → Copiar para IA**. São copiados a partitura, um resumo destas regras e os erros que o editor encontrou. Diga o que você quer e cole a resposta no lugar do script inteiro.
- Para copiar uma partitura impressa, anexe uma imagem ou uma página em PDF e peça: *“Copie esta partitura”*. O assistente precisa conseguir ler imagens. Compare o resultado com o original, compasso por compasso.
- Se o editor avisar sobre uma linha, cole a mensagem na conversa com o assistente e peça que ele corrija só essa linha.
- O prompt usa números (graus da escala). Para ler ou editar o resultado com nomes de notas, mude o editor para **cde** (`c d e f g a h`, com `h` para B, si); a música não muda.
- A referência completa é a [gramática do TonalScript](../grammar/GRAMMAR.pt.md).

---

Este prompt é publicado sob a [licença MIT](../LICENSE). Para usá-lo em um assistente, não é preciso citar a autoria; se você publicar uma cópia ou uma adaptação, mantenha o aviso de copyright e o texto da licença.
