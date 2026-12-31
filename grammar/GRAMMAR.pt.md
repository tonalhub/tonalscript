# Gramática do TonalScript

[Original em inglês](GRAMMAR.md)

O TonalScript escreve música em texto simples: melodia, ritmo, harmonia, letra, cifras, tablatura de violão e guitarra e bateria. Um arquivo do TonalScript pode ser lido em qualquer editor de texto, pode ser escrito à mão ou por um assistente de IA e abre no [editor do TonalScript](https://app.tonalscript.com/?lang=pt) como partitura e como som.

Esta é a gramática atual, a do TonalScript 0.25.19 (dezembro de 2026), e a única: uma forma que não está descrita aqui não é TonalScript. Todos os exemplos completos que aparecem em um bloco `tonalscript` foram verificados com o motor do TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Conteúdo: [Documento](#1-document) · [Altura](#2-pitch) · [Ritmo](#3-rhythm) · [Acordes e harmonia](#4-chords-and-harmony) · [Pautas](#5-staves-and-layers) · [Letra, cifras e texto](#6-lyrics-chord-charts-and-score-text) · [Forma](#7-form-and-repeats) · [Sinais de oitava](#8-octave-signs) · [Expressão](#9-articulation-and-expression) · [Bateria](#10-drums-and-percussion) · [Tablatura](#11-guitar-tab) · [Opções](#12-document-options) · [Formas exibidas](#13-typed-and-displayed-forms) · [Como escrever um script correto](#14-writing-a-correct-script)

<a id="1-document"></a>

## 1. Documento

Um documento é uma sequência de linhas. As tags são escritas entre os sinais de menor e maior: `<tempo=84>`, `<s>`, `<ly>`.

| Linha | Significado |
| --- | --- |
| `# Title` | Título. `## Subtitle` (subtítulo), `### Composer` (compositor), `#### Lyricist` (letrista), `##### Arranger` (arranjador) e `###### Copyright` funcionam do mesmo modo: escreva só o nome, um nível por linha. Vale a primeira linha de cada nível. |
| `<tempo=84> <4/4> <1=C>` | Configurações: andamento em semínimas, fórmula de compasso e tonalidade. |
| `<m1>` | Começa o compasso 1 e um novo sistema da partitura. `<m2>`, `<m3>` … começam compassos posteriores. |
| `<s> 1 2 3 5 \|` | Uma linha de música: a tag da pauta e depois as notas. |
| qualquer outra linha de palavras | Texto comum. Nunca soa e não aparece na partitura. |

Uma linha de notas sem tag continua a pauta da linha logo acima. Depois de uma linha em branco ou de uma linha de palavras, ela é texto comum, assim como notas escritas depois de uma tag que fica sozinha, como `<drum>`. Essa linha não soa, e o editor a indica em um aviso. Comece cada linha de música com a tag da sua pauta e não misture notas com parágrafos de texto.

### Configurações

- **Andamento** `<tempo=84>`: semínimas por minuto, 30–240. A indicação de andamento em palavras pode vir antes do número ou sozinha: `<tempo=Allegro 120>` mostra *Allegro* em negrito com ♩ = 120, e `<tempo=Andante mosso>` mostra as palavras e mantém o andamento que já estava valendo (60 quando abre a peça). As palavras começam com uma letra; um número no fim é sempre o andamento, então escreva “Tempo I”, não “Tempo 1”.
- **Fórmula de compasso** `<3/4>`, `<6/8>`: numerador de 1 a 16, denominador 2, 4, 8 ou 16. `<4/4=C>` mostra o compasso quaternário com o sinal C e `<2/2=C/>` mostra o compasso alla breve com ¢; o sinal só muda o que é impresso.
- **Tonalidade** `<1=C>`, `<1=F#>`, `<1=Bb>`; as tonalidades menores terminam em `m`: `<1=Am>`, `<1=C#m>`.

Uma configuração escrita depois de uma tag de compasso passa a valer a partir desse compasso, em todas as pautas: `<m5><tempo=90><3/4><1=G>`. Se houver uma linha em branco antes e a linha de uma pauta logo abaixo, essa linha de configuração também começa o trecho nesse compasso, como uma linha que só contém `<m5>`: uma voz ou uma letra que aparece ali pela primeira vez, como `<s.2>`, começa no compasso 5. Entre as linhas de um mesmo trecho, ela só muda a configuração.

### Anacruse

`<m0>` é um compasso de anacruse com a sua duração real. Depois dele vem `<m1>`. A linha de bateria começa em `<m1>` ou escreve a anacruse como uma pausa da mesma duração, por exemplo `<d> 0_ | x x x x |`. Não há suporte para toques de bateria na anacruse.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Quebras de página

`<page>` começa uma nova página no primeiro compasso escrito depois dela. Escreva essa tag sozinha em uma linha, acima do `<mN>` desse compasso, ou dentro de uma linha de música, antes do compasso. Ela só define a página na Paper View, na impressão e no PDF: notas, durações, números de compasso e reprodução continuam iguais. Uma página nova sempre começa também uma linha nova. Um `<page>` antes do primeiro compasso ou depois do último não faz nada.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Várias músicas em um script

Um `# Title` escrito abaixo da música começa outra música quando a escrita recomeça: as linhas sob o título definem uma fórmula de compasso, um andamento ou uma tonalidade, ou então uma pauta que já tem música é escrita de novo sem número de compasso ou a partir de um compasso anterior.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

A música anterior termina com uma barra final. A nova música começa em uma linha nova com os seus próprios nomes `#`–`#####` e mostra de novo a tonalidade, a fórmula de compasso e o andamento; a linha de copyright `######` pertence ao script inteiro. Escreva `<page>` acima do título se quiser uma página nova. Um `<mN>` indica um compasso do script inteiro, por isso a numeração continua: o editor escreve `<mN>` abaixo do segundo título e renumera essa música quando a parte de cima cresce ou diminui; na partitura impressa, cada música é contada de novo a partir de 1. A tonalidade, a fórmula de compasso e o andamento continuam valendo até que a nova música escreva os seus. Repetições, D.C. e D.S. e sinais de dinâmica nunca passam para outra música. Todas as músicas usam as mesmas pautas do script.

Uma linha que começa com `# ` é sempre um nome, nunca um comentário. Escreva comentários como linhas comuns de palavras, sem `#`.

<a id="2-pitch"></a>

## 2. Altura

### Números: graus da tonalidade

`1`–`7` são os graus da escala maior sobre a tônica da tonalidade, e `0` é uma pausa. Em Dó maior (C), `1` é C4 (dó central).

| Escreva | Significado |
| --- | --- |
| `1 2 3 4 5 6 7` | Em Dó maior: C D E F G A B (dó ré mi fá sol lá si) |
| `19` / `18` | Uma oitava acima / abaixo. `199` são duas oitavas acima. Cada marca a mais move mais uma oitava: `1888` são três oitavas abaixo. Marcas opostas se anulam: `198` = `1`. |
| `4#` / `7b` | Um semitom acima / abaixo. `##` e `bb` também são permitidos. |
| `0` | Pausa |

O mesmo número significa a mesma altura em qualquer lugar: em uma melodia, como nota superior de um acorde ou como o seu baixo.

**As tonalidades menores são escritas ao pé da letra.** Os números continuam sendo os graus da escala maior de mesma tônica, por isso a escala menor natural se escreve `1 2 3b 4 5 6b 7b`. Em Lá menor, um `3` sem acidente é C♯ e `3b` é C. Nenhum grau é abaixado automaticamente.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Letras: nomes das notas

O editor pode mostrar e editar a mesma música com nomes de notas em vez de números (visualização **cde**). As letras minúsculas são escritas à maneira alemã, `c d e f g a h`: `h` é B (si) e `hb` é B♭ (si bemol). As cifras com maiúsculas continuam internacionais: `[B]` é Si maior e `[Bb]` é Si♭ maior. As letras sem acidente seguem a armadura de clave: em Lá maior (A), `a h c d e f g` é A B C♯ D E F♯ G♯. Escreva `♮` para um bequadro, e `#` e `b` para um sustenido ou um bemol absolutos. As marcas de oitava `9`/`8` e todas as marcas de ritmo funcionam como nos números.

Os arquivos do TonalScript são gravados em números; o editor traduz entre as duas visualizações, e a troca nunca muda a música. Escolha na tela a que você lê com mais facilidade, mas escreva em números os arquivos e as respostas de uma IA: um arquivo de texto escrito com letras não toca (um `d` sozinho seria até lido como o acorde d). A exceção são as casas indicadas por letras na tablatura, como `{-dcaba}`, que são lidas da mesma forma em um arquivo.

<a id="3-rhythm"></a>

## 3. Ritmo

Uma nota sem marca é uma semínima. As marcas vêm depois da altura.

| Escreva | Significado |
| --- | --- |
| `1` | Semínima |
| `1_` `1__` `1___` | Colcheia, semicolcheia, fusa. Cada `_` divide o valor pela metade. |
| `1'` | Ponto de aumento: `1'` é uma semínima pontuada e `1_'`, uma colcheia pontuada. |
| `1-` `1--` `1---` | Cada `-` soma uma semínima: mínima, mínima pontuada, semibreve. |
| `1_ 1_~` | Ligadura de prolongamento: `~` fica na segunda nota, que repete a mesma altura. |
| `(1_2_3_)` | Tercina: três notas iguais no tempo de duas. |
| `(!1_2_3_)` | A mesma tercina, impressa sem colchete nem número. `!` vale para todas as quiálteras. |
| `0` `0_` `0-` | As pausas recebem as mesmas marcas. |
| `\|` | Barra de compasso. `\|\|` é uma barra dupla. |

Notas curtas escritas juntas são unidas pela mesma barra de ligação: `1_2_3_4_`. Um espaço começa um novo grupo: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Acordes e harmonia

### Notas simultâneas

As notas entre colchetes soam juntas e podem ser escritas de cima para baixo ou em qualquer ordem: `[531]` é G E C em Dó maior. As marcas de ritmo vêm depois do colchete: `[531]-` é uma mínima.

### Cifras em uma pauta

Uma letra maiúscula depois de `[` é a cifra de um acorde que soa: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Use a cifra internacional (B é si natural, Bb é B♭, si bemol). Letras minúsculas entre colchetes só são notas na visualização cde do editor; em um arquivo, escreva-as como números (`[531]`). Um acorde maior com sexta acrescentada se escreve como o acorde menor com sétima sobre o mesmo baixo, `[Am7/C]`, e não `[C6]`. São aceitas grafias comuns como `CM7`, `C^7`, `Cmin7`, `Cø7` e `C°7`.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funções harmônicas

Uma função dá nome a um acorde pelo seu papel na tonalidade. A letra maiúscula indica um acorde maior e a minúscula, um acorde menor. As letras seguem a teoria funcional alemã.

| Escreva | Em Dó maior (C) |
| --- | --- |
| `T` `S` `D` | Tônica C, subdominante F, dominante G (maiores) |
| `t` `s` `d` | Dó menor, Fá menor, Sol menor |
| `DD` / `SS` | Dominante da dominante (Ré maior) / subdominante da subdominante (Si♭ maior) |
| `Tp` `Sp` `Dp` | Acordes relativos (*Parallelklang*) menores: Lá menor, Ré menor, Mi menor |
| `TP` | Lá maior |
| `Tg` `Dg` | Acordes antirrelativos (*Gegenklang*): Mi menor, Si menor |
| `N` / `n` | Um semitom acima: Ré♭ maior / Ré♭ menor |
| `Dv` | Diminuto: B D F |
| `Dvv` | Sétima diminuta: B D F A♭. `DV` é o mesmo acorde. |

Veja como cada letra depois da primeira move o acorde:

| Letra | A partir de um acorde maior | A partir de um acorde menor |
| --- | --- | --- |
| `p` / `P` | a fundamental desce uma terça menor | a fundamental sobe uma terça menor |
| `g` / `G` | a fundamental sobe uma terça maior | a fundamental desce uma terça maior |
| `N` / `n` | a fundamental sobe um semitom | a fundamental sobe um semitom |
| `v` | a fundamental sobe uma terça maior, acorde diminuto | mesma fundamental, acorde diminuto |
| `v` depois de `v` | acrescenta a sétima diminuta | |

Uma letra de relação maiúscula dá um acorde maior; uma minúscula, um acorde menor. Regras:

- Uma função tem no máximo três letras, sem contar `v`.
- Só `DD` e `SS` repetem uma letra. Outro `T`, `S` ou `D` começa um novo acorde: `TSD` são três acordes, `T S D`.
- As letras de relação não se repetem: `Tpp` não é um acorde.
- O ritmo vem depois das letras: `T_` é um acorde de colcheia e `T_S_D_`, três acordes de colcheia.

**Cor e sétimas**, escritas depois das letras da função:

| Escreva | Acorde sobre C |
| --- | --- |
| `T'` / `T"` | Acorde com sétima C E G B♭ (C7) / com sétima maior C E G B (Cmaj7) |
| `T~` | Quarta suspensa C F G |
| `T9` | Segunda suspensa C D G |
| `T99` | Aumentado C E G♯ |
| `T8` / `T88` | Disposição drop 2 / drop 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–função–baixo (SFB)

Um número antes da função é a **nota superior**; o acorde é construído abaixo dela. Um número depois da função é o **baixo**. Um sinal de inversão no fim escolhe a inversão em vez de escrever o baixo.

| Escreva | Resultado em Dó maior |
| --- | --- |
| `5T` | Dó maior com G em cima: G E C |
| `19T` | C5 em cima: C5 G4 E4 |
| `5T1.` | G em cima, C4 escrito no baixo |
| `19T18.` | C5 G4 E4 sobre C3 |
| `T.` `T,` `T:` `T;` | Baixo na fundamental, na terça, na quinta, na sétima |
| `T/` `T\` | Baixo na segunda, na quarta |

Um sinal de inversão coloca o baixo no registro mais próximo abaixo do acorde. Um acorde tem no máximo quatro notas soando.

Uma nota superior que não pertence à tríade completa o acorde: `4T` é uma quarta suspensa (C F G), `7T` acrescenta a sétima maior, `6T` toca o acorde sobre o 6 (Lá menor, escrito `6Tp`) e `2T` mantém a terça e acrescenta a nona (C E G D). As marcas explícitas prevalecem: `2T9` é uma segunda suspensa.

A harmonia dura o mesmo que a primeira nota superior; se ela não existir, o mesmo que a primeira nota do baixo; e, se também não houver baixo, segue o ritmo da própria função (uma semínima quando não há marca).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Pautas e camadas

| Tag | Pauta |
| --- | --- |
| `<1>` `<2>` `<3>` | Pautas gerais em clave de sol, em ordem numérica |
| `<s>` `<a>` `<t>` `<b>` | Soprano, contralto, tenor (clave de sol com 8vb), baixo |
| `<p>` e depois `<rh>` e `<lh>` | Sistema de piano com mão direita e mão esquerda |
| `<g>` | Pauta de violão com tablatura |
| `<d>` / `<r>` | Bateria / percussão em uma só linha |

Um número depois da letra indica outra pauta do mesmo tipo (`<s2>`, `<rh2>`). Um ponto acrescenta uma camada (voz) independente na mesma pauta: `<s.2>`, `<rh.2>`. As tags de instrumento, sozinhas em uma linha, escolhem o som: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` e outras. Em uma pauta `<g>`, o instrumento também define o nome, a clave, a afinação e o estilo da tablatura: `<g> <lute>` mostra letras francesas, `<g> <theorbo>` números italianos, e um instrumento melódico como `<g> <cello>` não tem tablatura.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### As duas mãos

As duas mãos de um instrumento de teclado (`<rh>` e `<lh>`) formam par automaticamente. Isso vale para todos os instrumentos tocados com as duas mãos: piano, piano elétrico, órgão, cravo e os demais. Escreva notas em uma mão e funções sozinhas na outra. Uma função sozinha é a que não traz nota superior nem baixo escritos.

Uma função na mão esquerda fica abaixo da nota da mão direita. A mão esquerda toca um acorde que cabe em uma mão: o baixo na região grave (aproximadamente E2–D3) e duas notas internas logo acima dele, todas abaixo da nota da mão direita.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Aqui a mão esquerda toca G2 D3 G3 abaixo de B4, C3 E3 G3 abaixo de A4, D3 F♯3 A3 abaixo de G4, e G2 D3 B3 abaixo de F♯4, que é uma nota de passagem: o acorde continua sendo uma simples tônica.

Uma função na mão direita fica acima da nota da mão esquerda. Essa nota do baixo define a inversão (fundamental, terça, quinta ou sétima; com qualquer outra nota, o acorde fica no estado fundamental), a mão direita toca três vozes superiores em posição cerrada a partir de F3, e só a mão esquerda toca o baixo.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Aqui o segundo `T` fica sobre E3 e se torna `T,`. Um `D` sobre a sétima (F abaixo de G) é lido como V⁴₂.

- Abaixo de uma nota superior, uma função sem sinal de inversão fica no estado fundamental; um sinal de inversão ou um número de baixo escrito continua definindo o baixo. Uma nota superior que não é nota do acorde (uma nota de passagem) só define o registro.
- Onde a outra mão tem pausa, o acorde permanece no grave e toca ele mesmo todas as notas do acorde.
- As camadas formam par pelo número (`<rh.2>` com `<lh.2>`); se a outra mão não tiver uma camada com esse número, usa-se a primeira camada dela. Onde as duas mãos escrevem funções, nada forma par.
- Notas superiores escritas, baixos escritos, sinais de inversão e acordes entre colchetes ficam exatamente como foram escritos.

A disposição inteligente das vozes (Smart voicing, `<voicing=full>`) continua escolhendo entre as disposições possíveis sobre um baixo. Com ela e `<doubling=omit>`, as vozes superiores não repetem a nota do baixo em nenhuma oitava e, por isso, nunca se movem em oitavas com ele: uma tríade mantém as suas outras duas notas (a terça e a quinta, quando o baixo é a fundamental). Além disso, `<fifth=omit>` retira a quinta só onde restam duas notas superiores, como em um acorde com sétima (terça e sétima).

As cifras da análise seguem a mesma regra em todo lugar: quando o baixo de outra pauta é a sétima de um acorde escrito, a análise lê o acorde com sétima. Isso também vale quando a disposição inteligente omite a quinta do acorde.

### Outras pautas: `bass=` e `top=`

As pautas que não são as duas mãos de um mesmo instrumento nunca formam par automaticamente: vozes de coro, pautas numeradas, camadas de violão. Nelas, indique na tag a camada a seguir. `bass=` coloca cada função sozinha acima da nota que soa na camada indicada, como a mão direita sobre a esquerda; `top=` a coloca abaixo da nota que soa na camada indicada, como a mão esquerda sob a direita.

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

Escreva o atributo uma única vez; as linhas seguintes dessa camada usam a tag simples. Uma camada recebe `bass=` ou `top=`, nunca os dois. Entre duas mãos, o atributo só é necessário para um par diferente do automático.

Cada pauta tem a sua própria linha do tempo. As tags de compasso alinham as pautas: escreva `<m2>` antes do segundo compasso de cada pauta, ou coloque uma linha só com `<m2>` antes das pautas desse sistema.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Letra, cifras e texto na partitura

As linhas de dados vêm depois da pauta a que pertencem. O que aparece depois de `:` indica a pauta de forma explícita.

| Linha | Significado |
| --- | --- |
| `<ly> …` | Letra, uma sílaba por nota. `<ly:s>` é a letra do soprano e `<ly2:s>`, a segunda estrofe. `<ly^:s>` imprime a linha acima da pauta. |
| `<ch> …` | Cifras mostradas acima da pauta. Não soam. |
| `<fn> …` | Funções mostradas como numerais romanos abaixo da última pauta. Não soam. |
| `<tx> … </tx>` | Texto na partitura, em uma só linha. |
| `<pd> …` | Pedal de sustentação (piano) ou deixar soar (violão), uma marca por nota. São só dados, sem som próprio. |
| `<tb:g1> …` | Tablatura para a pauta de violão `g1` (seção 11). |

**Letra.** Separe as sílabas com espaços e mantenha as barras de compasso da música. Um hífen no fim une as sílabas de uma palavra (`Morn- ing`), `_` prolonga a sílaba anterior sobre a próxima nota e `*` pula uma nota. Um `^` depois da estrofe (`<ly^:s>`, `<ly2^:s.2>`) imprime essa linha acima da pauta, como em um solo que divide a pauta com o coro.

**Mais estrofes.** `<ly2:s>` abaixo de `<ly:s>` é a segunda estrofe e `<ly3:s>`, a terceira. Notas com mais de uma estrofe se repetem sozinhas (seção 7). `<lyric-repeat=off>` na linha de ajustes desativa isso: todas as estrofes continuam impressas, e as repetições escritas mantêm o seu número.

**Cifras.** Em um compasso só com acordes, eles dividem o compasso em partes iguais: em 4/4, `[C] [G]` coloca G no tempo 3. Quando o compasso tem um prolongamento, uma pausa ou uma marca de ritmo, os acordes seguem o ritmo das notas: um acorde sem marca é uma semínima, cada `-` o prolonga por mais uma semínima e `0` é uma pausa de semínima; assim, `[C] - - [G]` coloca G no tempo 4. `·` oculta um acorde no seu tempo. Uma linha `<ch>` é só uma indicação escrita; para ouvir os acordes, escreva-os em uma pauta.

**Barras de compasso nas linhas.** As linhas de letra, acordes, funções e pedal repetem as barras de compasso da sua música. `|`, `||`, `|]`, `|:`, `:|`, `:|*3`, `|>` e `>|` valem ali uma barra cada, na letra mesmo coladas a uma palavra. Só a linha de música define repetições e casas. Para imprimir uma barra dentro de uma palavra, coloque a palavra entre aspas: `"a|b"`. Um compasso vazio em uma linha de letra não pula nenhuma nota: escreva `*` para cada nota sem sílaba.

**Funções como cifras.** `<fn> T | D' T |` mostra I, V⁷, I em Dó maior. Em uma linha `<fn>`, `D` é a dominante; em uma linha `<ch>`, `D` é o acorde de Ré maior. Uma linha `<fn>` segue o mesmo ritmo de uma linha de cifras: `<fn> T - - D |` coloca I no tempo 1 e V no tempo 4, e `T_` ou `D__` encurtam uma função como em uma pauta. Colchetes em uma linha `<fn>` são cifras literais; escreva as funções sem colchetes.

**Texto na partitura.** `<tx> rit. </tx>` sozinho em uma linha vai para o primeiro compasso da linha de música acima; `<tx> <m5> a tempo </tx>` indica o compasso. Dentro de uma linha de música, marca aquele tempo. Entradas de conjunto, como “Tutti”, “Solo”, “S solo” ou “Chor”, aparecem em negrito, e indicações de interpretação, como “cresc.”, “dim.”, “rit.”, “poco a poco cresc.” ou “(cresc.)”, em itálico.

**Pedal.** Uma linha `<pd>` traz uma marca para cada ataque de nota: `P` pisa no pedal de sustentação nessa nota (se ele já estiver pressionado, troca o pedal), `*` solta o pedal depois dessa nota e `-` o deixa como está. `|` pode separar os compassos. No piano, as duas mãos compartilham o pedal, que aparece como colchetes Ped.; em uma pauta de violão, a mesma linha deixa as notas soarem. A reprodução, a exportação em MIDI e a saída MIDI seguem essa linha (CC64). Ela nunca muda as notas. No órgão, no cravo e em outros teclados sem pedal de sustentação, a linha é mantida, mas fica oculta e sem efeito.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Linhas de dados que ocupam várias linhas.** Uma linha de letra, de cifras ou de pedal fechada com a sua própria tag e uma barra inclinada pode ocupar várias linhas e é lida como uma só: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. As tags de pauta nunca são fechadas. A tablatura continua sem tag de fechamento: uma linha sem tag, logo abaixo, que começa com uma posição de tablatura dá sequência à mesma linha (seção 11).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Forma e repetições

| Escreva | Significado |
| --- | --- |
| `\|: … :\|` | Repetir uma vez (toca-se duas vezes) |
| `:\|*3` | Toca-se três vezes ao todo (2–16) |
| `\|>` … `:\|` | Casa de primeira vez. A casa de segunda vez vem depois do sinal de repetição; `>\|` encerra uma casa de segunda vez mais longa e `>\|\|` a encerra com o colchete fechado. |
| `%` | Repetir o compasso anterior; fica sozinho no seu compasso, também nas linhas de bateria |
| `\|\|` | Barra dupla |
| `\|]` | Barra final |
| `<m8><d.c. al fine>` | Saltos em um compasso: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Seção A a partir do compasso 1. `@[>ABBA]` define a ordem de execução. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Repetição das estrofes.** Em cada voz de uma canção, a repetição automática vai do primeiro ao último compasso em que uma nota tem duas ou mais estrofes, com todos os compassos intermediários. Se esses trechos se sobrepõem em vozes diferentes, eles compartilham uma só repetição. O maior número de estrofes em uma única nota define quantas vezes se toca, até 16. Uma repetição escrita tem prioridade quando se sobrepõe a outros compassos. Nos mesmos compassos vale o número maior, mas com casas de primeira e segunda vez fica o número escrito. Aqui a música soa duas vezes, uma por estrofe:

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

Uma ligadura de prolongamento (`~`) na primeira nota da casa de segunda vez continua a nota escrita antes da casa de primeira vez, não a última nota da casa de primeira vez. Aqui as duas casas sustentam o C do segundo compasso:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Sinais de oitava

`<+8>` toca a música seguinte dessa pauta uma oitava acima e desenha 8va; `<-8>`, uma oitava abaixo com 8vb. `<+0>` volta ao registro normal. Cada sinal substitui o anterior e eles nunca se somam; não têm tag de fechamento.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articulação e expressão

Uma ligadura de expressão envolve duas ou mais notas entre asteriscos simples. Todas as outras marcas são prefixos entre chaves, escritos imediatamente antes da nota, do acorde ou da função a que se aplicam. Os prefixos podem ser acumulados: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Escreva | Significado |
| --- | --- |
| `*1_2_ 3*` | Ligadura de expressão |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, acento, marcato, fermata |
| `{ppp}` … `{fff}` | Dinâmica: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dinâmica editorial: soa como a comum e é impressa entre parênteses |
| `3 {br}4` | Respiração depois do 3: escreva-a antes da nota que vem depois da respiração |
| `3 {cs}4` | Cesura depois do 3, escrita do mesmo modo |
| `{ap}[531]` | Acorde arpejado |
| `{2}1` `{32}1` | Apojaturas antes da nota |
| `*{2}3*` | Ligadura da apojatura à nota principal; os asteriscos envolvem só esse par |
| `{tr}3` | Trinado com a nota superior da escala; `{tr#}` / `{trb}` a alteram |
| `{mo}` / `{mo/}` | Mordente superior / inferior |
| `{tm}` `{tm/}` `{tm//}` | Trêmolo em fusas, colcheias, semicolcheias |
| `{tn}5` / `{tn/}5` | Grupeto / grupeto invertido; `{tn#}` / `{tnb}` alteram a nota superior |
| `{cr}1` … `{/cr}4` | Sinal gráfico de crescendo; `{/cr}` o encerra antes da nota em que ele termina |
| `{dim}1` … `{/dim}4` | Sinal gráfico de diminuendo, encerrado do mesmo modo |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Acentos de dinâmica em uma só nota; depois de `{fp}`, continua-se em piano |
| `{fe}0` `{f}0` | Fermata ou dinâmica sobre uma pausa |
| `{ca}4` / `{(ca)}4` | Acidente de cortesia, simples ou entre parênteses; o som não muda |
| `{f0}` … `{f5}` | Número do dedo (0 = corda solta); em um acorde, um dígito por nota a partir da mais grave: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Número da corda em um círculo; `{f2}{s3}5` combina os dois |
| `·` `·_` `·'` | Pausa invisível: ocupa o seu tempo na camada e não imprime nada, também dentro de uma quiáltera: `(1_·_3_)` |

Notas acentuadas soam mais fortes e notas em staccato duram a metade. Cordas, madeiras e metais solistas moldam as duas como um intérprete: o staccato salta e some logo, o acento começa forte e se acomoda. Um sinal de crescendo ou diminuendo também termina antes da próxima dinâmica ou do próximo sinal desse tipo na sua parte. Uma dinâmica vale para a sua própria voz; uma voz sem dinâmica própria segue as indicações das outras vozes da sua pauta. `<groove=swing>` ou `<groove=inegal>` muda a execução, não a notação. O swing atrasa todas as notas que começam na colcheia fraca do tempo, também depois de uma nota pontuada, de uma ligadura de prolongamento ou de uma pausa.

Na visualização cde, uma indicação completa tem prioridade sobre uma apojatura: `{f}g` é um sol em forte. A apojatura fá se escreve `{f_}g`.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Mais sinais para teclado.** Estes sinais vêm de edições impressas para teclado. Os ornamentos usam as notas da tonalidade e cabem dentro da nota escrita.

| Escreva | Significado (notas de exemplo em dó maior) |
| --- | --- |
| `{mo~}5` | Mordente superior longo: G A G A G |
| `{mo+}5` | Mordente superior que termina a partir de baixo: G A G F G |
| `{upprall}5` | A partir da nota inferior e depois duas vezes de cima: F G A G A G |
| `{upmordent}5` | O mesmo, com mais uma subida a partir de baixo no fim: F G A G A G F G |
| `{downprall}5` | De cima, passando pela nota inferior: A G F G A G |
| `{downmordent}5` | O mesmo, com mais uma subida a partir de baixo no fim: A G F G A G F G |
| `{prallmordent}5` | Duas vezes de cima e depois uma de baixo: A G A G F G |
| `{downprall+}5` | `{downprall}` com a nota inferior um semitom acima: A G F♯ G A G |
| `{prallmordent+}5` | `{prallmordent}` com as duas notas vizinhas um semitom acima: A♯ G A♯ G F♯ G |
| `{mordentturn}5` | Um mordente inferior e depois um grupeto retardado |
| `5 {lateturn+}5~` | Grupeto em uma nota unida por ligadura de prolongamento: a nota é mantida durante o primeiro terço e depois vem o grupeto com as duas notas vizinhas um semitom acima |
| `{ap+}[531]` | Um único arpejo da nota mais grave à mais aguda pelas duas mãos; escreva-o no acorde de cada mão |
| `{lowerstaff}58` | Em `<rh>`: imprime a nota na pauta da mão esquerda. A mão direita continua a tocá-la. |
| `:\|{fe}` | Fermata acima e abaixo da barra de repetição de uma parte de teclado. É apenas impressa; nenhuma nota fica mais longa. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Trechos inteiros.** Uma marca de fechamento depois da última nota faz `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` ou `{fe}` valer para todas as notas até o fechamento: `{st}1 2 3 4{/st}`. Um prefixo sem a sua própria marca de fechamento continua valendo para uma só nota. Esses trechos podem atravessar barras de compasso e se combinar: `{st}{ac}1 2{/ac} 3{/st}`. A dinâmica não tem essa forma, porque cada dinâmica vale até a próxima.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

As **notas-guia** (deixas) são tocadas, mas não cantadas, como uma introdução escrita na pauta da voz. `{cu}` … `{/cu}` as imprime no tamanho normal e `{cu-}` … `{/cu-}`, em tamanho pequeno. Elas soam com som de piano, a Chimera nunca as canta e as linhas de letra as pulam, por isso a letra não precisa de `*` para elas. Onde as notas-guia coincidem com notas cantadas, escreva-as em outra camada (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` e `{cs}` pertencem à nota anterior da pauta e precisam de uma nota depois; não mudam as durações. Um trecho coral com indicações de andamento em palavras, uma dinâmica editorial, uma respiração, uma cesura e letra acima da pauta:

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

## 10. Bateria e percussão

`<d>` é uma bateria e `<r>`, uma pauta de percussão de uma só linha. Em `<d>` cada instrumento é uma letra; os números de 1 a 9 escrevem as mesmas letras.

| Tecla | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Letra | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Som | bumbo | caixa | chimbal fechado | tom grave | tom médio | tom agudo | prato de ataque (crash) | prato de condução (ride) | chimbal aberto |

A maiúscula acrescenta um acento (`S`). `[kx]` soam juntos, `(k_s_x_)` é uma tercina, `{s}s` é uma apojatura, `{tm}s` é um rufo e `0` é uma pausa. `·` deixa um tempo em silêncio sem desenhar a pausa. `<ly:d>` serve para escrever a manulação, como `R L R L`. Outros toques: `sb` nota fantasma na caixa, `s#` toque no aro (cross-stick), `kb` bumbo acústico, `xb` chimbal com o pedal, `r#` cúpula do prato de condução, `c#` splash e `rb` prato china.

Em `<r>` os números são instrumentos de percussão. `b` ou `#` depois do número dá outro som:

| Número | sozinho | com `b` | com `#` |
| --- | --- | --- | --- |
| `1` | maracas | cabasa | vibraslap |
| `2` | cowbell | agogô grave | agogô agudo |
| `3` | triângulo aberto | triângulo abafado | conga grave |
| `4` | bongô agudo | bongô grave | conga aguda aberta |
| `5` | güiro curto | conga aguda abafada | güiro longo |
| `6` | bloco de madeira agudo | bloco de madeira grave | timbale agudo |
| `7` | palmas | apito curto | apito longo |
| `8` | claves | cuíca abafada | timbale grave |
| `9` | pandeirola | pandeirola abafada | cuíca aberta |

As letras da bateria também valem em `<r>`, onde `t` é uma pandeirola. Em `<d>`, um instrumento de percussão se escreve com o seu nome entre chaves, como `{claves}`, `{hi-bongo}` ou `{hand-clap}`.

**Indicações.** As duas linhas aceitam `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` e as dinâmicas, os sinais de crescendo e diminuendo e os trechos marcados da seção 9: `{mf}c--- | {f}c--- |` ou `{st}1 2{/st} {ac}8 {fe}0 |`. O acento deixa o mesmo som mais forte. Ligaduras de expressão e ornamentos de altura como `{tr}` não se usam aqui.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tablatura de violão e guitarra

Uma linha de tablatura fixa as cordas e as casas exatas. Uma posição entre chaves percorre as cordas da mais grave (corda 6) à mais aguda (corda 1); `-` deixa uma corda sem tocar e `x` é um ataque com a corda abafada. As casas de 0 a 11 são `0123456789AB`; um ponto em cima soma 12.

Digite `_` ou `__` depois da posição. O Script coloca uma ou duas linhas embaixo de cada casa tocada e de cada `x` abafado. Por exemplo, `{-3----}_` vira `{-3̲----}` e `{0--23-}__` vira `{0̳--2̳3̳-}`. Para uma colcheia pontuada, digite `_'`. O apóstrofo aparece uma só vez, depois da chave de fechamento, como em `{-3̲----}'` ou `{-3̲2̲0̲1̲0̲}'`. Uma semínima pontuada se escreve `{x32010}'`. O `-` que prolonga a duração vem por último, como em `{x32010}'-`.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` e `<capo=2>` configuram o instrumento antes da tablatura. Na visualização cde, as mesmas casas são escritas com letras (`{-dcaba}`). A gramática completa da tablatura, com alaúdes e ordens duplas de cordas, está na referência de tablatura do editor.

A tablatura pode continuar em outra linha: uma linha logo abaixo que começa com uma posição dá sequência à anterior sem uma nova tag. Chaves curtas como `{ff}` ou `{2}` no começo de uma linha são um prefixo de expressão ou de apojatura, não uma posição.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Dois pontos em cima (um ao lado do outro) somam 24. Um número antes de uma posição prende essa nota a essas cordas: `<tb:g1> 1{----1-} 3{----5-} |`.

Em uma pauta de violão, os números de dedo e de corda (seção 9) orientam a tablatura automática: `{f0}` pede uma corda solta, `{f1}`–`{f4}`, uma nota pressionada, e `{sN}`, a corda N. As posições escritas na tablatura não são movidas.

<a id="12-document-options"></a>

## 12. Opções do documento

| Tag | Efeito |
| --- | --- |
| `<voicing=full>` | Disposição inteligente das vozes (Smart voicing): as funções escolhem uma condução de vozes fluente ao longo da frase. As notas superiores e os baixos escritos não mudam. |
| `<voicing=off>` | Padrão: cada função usa a sua disposição cerrada abaixo da nota superior. Se quatro vozes não comportam todas as notas, a quinta justa sai primeiro e depois a fundamental de um acorde de sétima. A terça e a sétima ficam, e um aviso informa que falta uma nota. |
| `<fifth=omit>` / `<fifth=keep>` | A disposição inteligente pode omitir a quinta justa / mantém a quinta |
| `<doubling=omit>` / `<doubling=allow>` | Sem notas duplicadas nas vozes internas / duplicações permitidas |
| `<third=omit>` | Acordes sem terça (power chords) |
| `<temperament=just>` | Afinação da reprodução: `equal` (padrão), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 em Hz, 380–480 (padrão 440) |

Sem as tags de quinta, duplicação e terça, a disposição completa (full) mantém os acordes completos. Se você escrever uma delas, escreva tanto `fifth` quanto `doubling`, para que o resultado fique explícito.

<a id="13-typed-and-displayed-forms"></a>

## 13. O que você digita e o que aparece

O editor mostra algumas marcas como símbolos combinados. As duas grafias significam a mesma coisa, e os arquivos podem usar qualquer uma delas.

| Digitado | Exibido |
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

Um acidente é gravado como um único traço combinado na posição do acidente, seja qual for a ordem em que foi digitado: `4#9`, `49#` e `4̇#` se tornam `4̸̇`; `3b9` se torna `3̶̇`. Para procurar sustenidos ou bemóis em um arquivo salvo, procure o traço (U+0338 para o sustenido, U+0336 para o bemol). Texto colado na forma Unicode composta, como `ḃ` ou `ḅ`, é lido como `b` com o ponto de oitava combinado.

<a id="14-writing-a-correct-script"></a>

## 14. Como escrever um script correto

Esta seção reúne os erros mais frequentes das pessoas e dos assistentes de IA, cada um com a regra que o evita.

### Em que oitava está um número

Os números sozinhos, `1`–`7`, ficam em uma mesma oitava. Essa oitava começa na tônica da tonalidade, que está na altura do dó central (C4) ou acima, mas abaixo de C5. Um `8` ou um `9` depois de um número desce ou sobe uma oitava; eles nunca são graus.

| Tonalidade | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| Lá menor (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Nenhuma pauta muda o registro para você: um `1` em `<b>` ou `<lh>` é a mesma altura que um `1` em `<s>`. Escreva o baixo e a mão esquerda com `8` ou `88`. Extensões usuais, com os números de Dó maior: soprano `1`–`59` (C4–G5), contralto `58`–`29` (G3–D5), tenor `18`–`5` (C3–G4), baixo `388`–`1` (E2–C4); mão esquerda do piano, aproximadamente `188`–`1` (C2–C4). As cifras escritas em uma pauta (`[C]`, `[Am]`) soam em torno do dó central em qualquer pauta; por isso, a mão esquerda e o baixo são escritos com números.

### Contar um compasso

Conte cada compasso em semínimas. A soma deve ser igual à da fórmula de compasso: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Só a anacruse `<m0>` é mais curta.

| Compasso em 4/4 | Contagem | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | correto |
| `3- 2 1-` | 2 + 1 + 2 = 5 | sobra um tempo |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | correto |

Em 6/8, um tempo é uma semínima pontuada: `1' 2'`, `1_2_3_ 4_5_6_` e `1--` são compassos completos.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Uma letra que se encaixa

Em cada compasso, as sílabas mais os sinais `_` e `*` devem somar as notas desse compasso; as pausas e a segunda nota de uma ligadura de prolongamento não recebem sílaba. Mantenha na linha da letra as barras de compasso da música. Coreano, japonês e chinês levam um caractere por nota, separados por espaços.

### Casas de repetição

`|>` marca só o começo da casa de primeira vez, que termina com `:|`. A casa de segunda vez começa logo depois desse sinal de repetição e não tem marca de abertura: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Só uma casa de segunda vez com mais de um compasso precisa de `>|` (ou `>||`) no fim. Uma ligadura de prolongamento para a casa de segunda vez (`~` na sua primeira nota) continua a nota anterior a `|>`.

### Violão e guitarra

Uma linha de tablatura é a parte inteira do violão: ela imprime a pauta e a tablatura e também soa. Não escreva de novo os mesmos acordes em uma linha de pauta `<g>`, ou o violão vai tocá-los duas vezes. Em uma posição, `-` é uma corda que não se toca e `x` é um toque percussivo com a corda abafada: o acorde de Ré maior com cordas soltas é `{--0232}`, não `{xx0232}`.

### Uma lista de verificação curta

1. Uma linha de configurações com andamento, fórmula de compasso e tonalidade; as tonalidades menores terminam em `m`.
2. Cada linha de música começa com a tag da sua pauta; `<p>`, `<guitar>` e `<drum>` ficam sozinhas na sua linha.
3. Cada compasso de cada pauta soma o que indica a fórmula de compasso, e todas as pautas de um sistema têm o mesmo número de compassos.
4. O baixo e a mão esquerda usam `8` ou `88`; as vozes mantêm a sua ordem e a sua extensão.
5. Em tonalidades menores, `3b`, `6b` e `7b` para a menor natural; `7` só para a sensível.
6. A letra se encaixa nas notas, compasso por compasso.

---

Gramática do TonalScript © 2026 o projeto TonalScript. Este documento está licenciado sob a [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Você pode compartilhá-lo e adaptá-lo, inclusive para fins comerciais, desde que cite a autoria. A licença não abrange os nomes “TonalScript” e “TonalPad”.
