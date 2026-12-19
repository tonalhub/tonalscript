# Gramática do TonalScript

TonalScript escreve música como texto simples: melodia, ritmo, harmonia, letras, tabelas de acordes, guitarra TAB e bateria. Um arquivo TonalScript pode ser lido em qualquer editor de texto, pode ser escrito à mão ou por um assistente AI e abre no [editor do TonalScript](https://app.tonalscript.com) como notação e som.

Este guia descreve a **gramática 1.0** implementada no TonalScript 0.20 (dezembro de 2026). Todos os exemplos completos em blocos `tonalscript` foram conferidos com o mecanismo TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Sumário: [Documento](#1-document) · [Altura das notas](#2-pitch) · [Ritmo](#3-rhythm) · [Acordes e harmonia](#4-chords-and-harmony) · [Pautas e camadas](#5-staves-and-layers) · [Letra, cifras e texto da partitura](#6-lyrics-chord-charts-and-score-text) · [Forma e repetições](#7-form-and-repeats) · [Sinais de oitava](#8-octave-signs) · [Articulação e expressão](#9-articulation-and-expression) · [Bateria e percussão](#10-drums-and-percussion) · [Tablatura de violão](#11-guitar-tab) · [Opções do documento](#12-document-options) · [Notação digitada e exibida](#13-typed-and-displayed-forms) · [Grafias descontinuadas](#14-retired-spellings) · [Como escrever um script correto](#15-writing-a-correct-script)

<a id="1-document"></a>

## 1. Documento

Um documento é uma sequência de linhas. As tags são escritas entre colchetes angulares: `<tempo=84>`, `<s>`, `<ly>`.

| Linha | Significado |
| --- | --- |
| `# Title` | Título. `## Subtitle`, `### Composer`, `#### Lyricist`, `##### Arranger` e `###### Copyright` funcionam da mesma maneira: escreva apenas o nome, um nível por linha. A primeira linha de cada nível conta. |
| `<tempo=84> <4/4> <1=C>` | Configurações: andamento de semínima, fórmula de compasso e tonalidade. |
| `<m1>` | Inicia o compasso 1 e um novo sistema de pautas musicais. `<m2>`, `<m3>`… iniciar medidas posteriores. |
| `<s> 1 2 3 5 \|` | Uma linha musical: uma etiqueta de pauta musical e depois notas. |
| qualquer outra linha de palavras | Texto simples. Nunca toca e não aparece na partitura. |

Uma linha de notas sem etiqueta continua a pauta musical escrita acima dela (pauta musical 1 se não houver nenhuma), mesmo depois de uma linha em branco. Comece cada linha musical com sua etiqueta de pauta musical e mantenha as notas fora dos parágrafos em prosa.

### Configurações

- Tempo `<tempo=84>`: semínimas por minuto, 30–240. As palavras do andamento podem ficar antes do número ou sozinhas: `<tempo=Allegro 120>` imprime *Allegro* em negrito com ♩ = 120, e `<tempo=Andante mosso>` imprime as palavras e mantém o andamento já em execução ( 60 quando abre a peça). As palavras começam com uma letra; um número final é sempre o andamento, então escreva "Tempo I", não "Tempo 1".
- Fórmula de compasso  `<3/4>`, `<6/8>` : numerador 1–16, denominador 2, 4, 8 ou 16.
- Tonalidade  `<1=C>`, `<1=F#>`, `<1=Bb>`; tonalidade menor termina em `m`: `<1=Am>`, `<1=C#m>`.

Uma configuração colocada após uma etiqueta de compasso muda desse compasso em diante, para todas as pautas musicais: `<m5><tempo=90><3/4><1=G>`. Depois de uma linha em branco e com uma linha de pauta musical logo abaixo dela, tal linha também inicia a passagem naquele compasso, como uma linha `<m5>` nua: uma linha de voz ou letra escrita primeiro ali, como `<s.2>`, começa no compasso 5. Entre as linhas de uma passagem apenas muda a configuração.

### Anacruse

`<m0>` é uma medida de anacruse com seu comprimento real. `<m1>` segue.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

<a id="2-pitch"></a>

## 2. Altura das notas

### Graus da tonalidade

`1` – `7` são os graus da escala maior na nota tônica da tonalidade musical, `0` é uma pausa. Em C, `1` é C4 (meio C ).

| Escreva | Significado |
| --- | --- |
| `1 2 3 4 5 6 7` | Em C: C D E F G A B |
| `19` / `18` | Uma oitava para cima/para baixo. `199` está duas oitavas acima. Marcas opostas canceladas: `198` = `1`. |
| `4#` / `7b` | Um semitom para cima/para baixo. `##` e `bb` são permitidos. |
| `0` | Descanse |

O mesmo número significa o mesmo tom musical onde quer que apareça: numa melodia, como nota superior de um acorde ou como seu baixo.

Em tonalidades menores, os números mantêm os graus da escala maior de mesma tônica. Escreva a escala menor natural como `1 2 3b 4 5 6b 7b`. Em A menor, `3` é C♯ e `3b` é C. Nenhum grau é abaixado automaticamente.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Letras: nomes de notas

O editor pode mostrar e editar a mesma música com nomes de notas em vez de números (visualização cde ). As letras são `c d e f g a h`; `h` é B e `hb` é B♭, como na Alemanha e em grande parte da Europa. As letras nuas seguem a assinatura da tonalidade musical: em A maior, `a h c d e f g` é A B C♯ D E F♯ G♯. Escreva `♮` para um natural, `#` e `b` para um sustenido ou bemol absoluto. As marcas de oitava `9` / `8` e todas as marcas de ritmo funcionam como números.

Os números são a forma armazenada de um arquivo TonalScript; o editor traduz entre as duas visualizações e a alternância nunca altera a música. Escolha o que você lê mais facilmente na tela, mas escreva os arquivos, e o AI responde, em números: um arquivo de texto simples escrito em letras não toca (um `d` simples seria até lido como o acorde d). Os trastes de letras TAB, como `{-dcaba}`, são a exceção e são lidos da mesma forma em um arquivo.

<a id="3-rhythm"></a>

## 3. Ritmo

Uma nota sem marca de duração vale uma semínima. Escreva as marcas de duração após a altura da nota.

| Escreva | Significado |
| --- | --- |
| `1` | Semínima |
| `1_` `1__` `1___` | Oitavo, décimo sexto, 32º. Cada `_` divide o valor pela metade. |
| `1'` | Pontilhado: `1'` é um quarto pontilhado, `1_'` é um oitavo pontilhado. |
| `1-` `1--` `1---` | Cada `-` adiciona um quarto: metade, metade pontilhada, inteiro. |
| `1_ 1_~` | Ligadura de prolongamento: O sinal `~` vai na segunda nota, que tem a mesma altura. |
| `(1_2_3_)` | Tercina: três notas iguais no tempo de duas. |
| `0` `0_` `0-` | Os descansos recebem as mesmas notas. |
| `\|` | medir linhas. `\|\|` é uma medida dupla. |

Notas curtas escritas juntas compartilham um feixe: `1_2_3_4_`. Um espaço inicia um novo grupo de feixes: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Acordes e harmonia

### Notas juntas

As notas entre colchetes soam juntas, escritas de cima para baixo ou em qualquer ordem: `[531]` é G E C em C. O colchete leva marcas de ritmo depois: `[531]-` é uma mínima.

### Símbolos de acordes em uma pauta musical

Uma letra maiúscula após `[` é um símbolo de acorde sonoro: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Use raízes internacionais (B é B natural, Bb é B♭). Letras minúsculas entre colchetes são notas literais apenas na visualização cde do editor; em um arquivo, escreva-os como números ( `[531]` ). O acorde maior A com uma sexta adicionada é escrito como sua sétima menor sobre o mesmo baixo, `[Am7/C]`, não `[C6]`. Ortografias comuns como `CM7`, `C^7`, `Cmin7`, `Cø7` e `C°7` são aceitas.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funções harmônicas

Uma função nomeia um acorde de acordo com seu papel na tonalidade. Maiúsculas são maiores, minúsculas são menores.

| Escreva | Em C principal |
| --- | --- |
| `T` `S` `D` | Tônica C, subdominante F, dominante G (maior) |
| `t` `s` `d` | C menor, F menor, G menor |
| `DD` / `SS` | Dominante do dominante (D maior) / subdominante do subdominante (B♭ maior) |
| `Tp` `Sp` `Dp` | Acordes menores relativos: A menor, D menor, E menor |
| `TP` | A principal |
| `Tg` `Dg` | Acordes contra-relativos: E menor, B menor |
| `N` / `n` | Um semitom acima: D♭ maior / D♭ menor |
| `Dv` | Diminuído: B D F |
| `Dvv` | Sétimo diminuto: B D F A♭. `DV` é o mesmo acorde. |

Como cada letra após a primeira move o acorde:

| Carta | De um acorde maior | De um acorde menor |
| --- | --- | --- |
| `p` / `P` | Desce a fundamental uma terça menor | Sobe a fundamental uma terça menor |
| `g` / `G` | Sobe a fundamental uma terça maior | Desce a fundamental uma terça maior |
| `N` / `n` | Sobe a fundamental um semitom | Sobe a fundamental um semitom |
| `v` | Sobe a fundamental uma terça maior e forma um acorde diminuto | Mantém a fundamental e forma um acorde diminuto |
| `v` depois de `v` | adiciona a sétima diminuta |  |

Uma letra maiúscula dá um acorde maior, uma letra minúscula um acorde menor. Regras:

- Um caminho possui no máximo três letras, sem contar `v`.
- Apenas `DD` e `SS` repetem uma letra. Outro `T`, `S` ou `D` inicia um novo acorde: `TSD` são três acordes, `T S D`.
- As letras de relação não se repetem: `Tpp` não é um acorde.
- O ritmo vem depois do caminho: `T_` é um acorde de colcheia, `T_S_D_` três acordes de colcheia.

Cor e sétimas , escrito após o caminho:

| Escreva | Acorde em C |
| --- | --- |
| `T'` / `T"` | Acorde de sétima C E G B♭ (C7) / sétima maior C E G B (Cmaj7) |
| `T~` | Quarto suspenso C F G |
| `T9` | Segundo suspenso C D G |
| `T99` | C E G♯ aumentado |
| `T8` / `T88` | Solte a voz 2 / solte a voz 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–Função–Baixo (SFB)

Um número antes da função é a nota superior  ; o acorde é construído abaixo dele. Um número após a função é o baixo  . Uma figura no final escolhe uma inversão em vez de escrever o baixo.

| Escreva | Resultado em C |
| --- | --- |
| `5T` | C principal com G no topo: G E C |
| `19T` | C5 em cima: C5 G4 E4 |
| `5T1.` | G em cima, C4 escrito no baixo |
| `19T18.` | C5 G4 E4 sobre C3 |
| `T.` `T,` `T:` `T;` | Baixo na tônica, terça, quinta, sétima |
| `T/` `T\` | Baixo no segundo, no quarto |

Uma figura coloca seu baixo no registro mais próximo abaixo do acorde. Um acorde tem no máximo quatro notas sonoras.

Uma nota superior fora de uma tríade simples a completa: `4T` é uma quarta suspensa (C F G), `7T` adiciona a sétima maior, `6T` toca o acorde em 6 (A menor, escrito `6Tp`) e `2T` mantém a terça como uma nona adicionada ( C E G D). Marcas explícitas de vitória: `2T9` é um segundo suspenso.

A harmonia dura tanto quanto a primeira nota superior, caso contrário, a primeira nota grave, caso contrário, o ritmo próprio da função (uma semínima por padrão).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Pautas e camadas

| Etiqueta | equipe musical |
| --- | --- |
| `<1>` `<2>` `<3>` | Pautas musicais gerais, clave de sol, em ordem numérica |
| `<s>` `<a>` `<t>` `<b>` | Soprano, alto, tenor (agudos 8vb), baixo |
| `<p>`, depois `<rh>` e `<lh>` | Pauta musical de piano de cauda com mão direita e esquerda |
| `<g>` | Pauta musical de guitarra com TAB |
| `<d>` / `<r>` | Kit de bateria / percussão de uma linha |

Um número após a letra nomeia outra pauta musical desse tipo (`<s2>`, `<rh2>`). Um ponto adiciona uma camada independente (voz) na mesma pauta musical: `<s.2>`, `<rh.2>`. Tags de instrumentos em sua própria linha escolhem o som: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` e outros.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Camadas contínuas

Uma camada pode obter graves de outra camada: escreva `bass=` e o nome da camada na tag da camada. Cada função escrita sem uma nota superior, baixo ou figura fica sobre a nota que soa naquela camada de baixo quando começa, e essa nota baixo escolhe a inversão (tônica, terça, quinta ou sétima; qualquer outra nota mantém a posição fundamental). A camada reproduz três vozes superiores em posição próxima de F3 para cima; a camada de baixo sozinha toca o baixo.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Aqui o segundo `T` fica sobre E3 e se torna `T,`. Um `D` acima do sétimo (F sob G) indica V⁴₂. Funções com números escritos ou um algarismo os mantêm exatamente. Escreva `bass=` uma vez; linhas posteriores podem usar o `<rh.2>` simples. A voz inteligente (`<voicing=full>`) ainda escolhe entre as vozes daquele baixo. Com o Smart Voicing e o `<doubling=omit>`, as vozes superiores não repetem a classe de tom musical da nota grave, por isso nunca se movem em oitavas com o baixo: uma tríade mantém seus outros dois tons (sobre um baixo fundamental, terça e quinta). `<fifth=omit>` então elimina a quinta apenas onde restam dois tons superiores, como em um acorde de sétima (terceira e sétima).

Os rótulos de acordes seguem a mesma regra em todos os lugares: quando o baixo de outra pauta musical é a sétima de um acorde escrito, a análise lê o acorde de sétima. Isso também vale quando a voz inteligente deixa de fora a quinta do acorde.

### Camadas superiores e emparelhamento de mãos de piano

Uma camada superior é o espelho de uma camada contínua: escreva `top=` e o nome de uma camada. Cada função escrita sem sua própria nota superior fica abaixo da nota que soa naquela camada quando ela começa. A camada nomeada toca a nota superior; a camada superior toca um acorde que uma mão pode alcançar abaixo dela: o baixo na faixa de graves (cerca de E2 – D3) e duas notas internas próximas ao baixo, todas abaixo da nota superior. Uma função sem figura está na posição raiz; figuras e números de baixo escritos ainda escolhem o baixo. Uma nota superior que não é um tom de acorde (uma nota de passagem) apenas define o registro. Onde a camada nomeada repousa, o acorde permanece grave e toca cada tom do acorde. Uma camada leva `bass=` ou `top=`.

Em uma pauta musical de piano de cauda (`<p>`), as duas mãos formam pares sem atributo. Uma função simples em `<lh>` fica abaixo da nota da mão direita exatamente como em `top=`, e uma função simples em `<rh>` fica acima da nota da mão esquerda exatamente como acontece com `bass=`. Pareamento de camadas por número (`<rh.2>` com `<lh.2>`). Onde ambas as mãos escrevem funções, nada forma pares. As notas principais escritas, os baixos escritos e os acordes de colchetes permanecem exatamente como foram escritos. Escreva `top=` ou `bass=` para outra camada, ou para partes de órgão, cravo e coro, que nunca emparelham automaticamente.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Aqui a mão esquerda toca G2 D3 G3 em B4, C3 E3 G3 em A4, D3 F♯3 A3 em G4 e G2 D3 B3 sob F♯4, que é uma nota de passagem: o acorde permanece uma tônica simples.

Cada pauta musical mantém sua própria linha do tempo. As etiquetas de medida alinham as pautas musicais: escreva `<m2>` antes do segundo compasso de cada pauta musical ou coloque uma linha `<m2>` independente antes das pautas musicais desse sistema.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Letra, cifras e texto da partitura

As linhas de dados seguem a pauta musical à qual pertencem. Um alvo após `:` nomeia explicitamente a pauta musical.

| Linha | Significado |
| --- | --- |
| `<ly> …` | Letra, uma sílaba por nota. `<ly:s>` tem como alvo o soprano, `<ly2:s>` é o verso 2. `<ly^:s>` imprime a linha acima da pauta musical. |
| `<ch> …` | Símbolos de acordes mostrados acima da pauta musical. Silencioso. |
| `<fn> …` | Funções mostradas em algarismos romanos abaixo da pauta musical inferior. Silencioso. |
| `<tx> … </tx>` | Texto na partitura, em uma linha. |
| `<pd> …` | Pedal de sustentação (piano) ou let ring (guitarra), uma marca por nota. Dados silenciosos. |
| `<tb:g1> …` | Guitarra TAB para pauta musical `g1` (seção 11). |

Letras . Separe as sílabas com espaços e mantenha os compassos da música. Um hífen final une uma palavra ( `Morn- ing` ), `_` estende a sílaba anterior sobre a próxima nota e `*` pula uma nota. Um `^` após o verso (`<ly^:s>`, `<ly2^:s.2>`) imprime essa linha acima da pauta musical, como para um solo que compartilha uma pauta musical com o coro.

Gráficos de acordes . Em um compasso apenas de acordes, os acordes dividem o compasso igualmente: em 4/4, `[C] [G]` coloca G na batida 3. Com uma espera, pausa ou marca de ritmo no compasso, os acordes usam ritmo de nota: um acorde não marcado é uma semínima, cada `-` o segura por um quarto a mais e `0` é uma pausa de um quarto, então `[C] - - [G]` coloca G na batida 4. `·` esconde um acorde em sua batida. Uma linha `<ch>` é apenas um rótulo; para ouvir acordes, escreva-os em uma pauta musical.

Funções em um gráfico. `<fn> T | D' T |` rotula I, V⁷, I em C. Em uma linha `<fn>`, `D` significa o dominante; em uma linha `<ch>`, `D` é o acorde maior D. Uma linha `<fn>` mantém o mesmo ritmo de uma linha de acordes: `<fn> T - - D |` coloca I na batida 1 e V na batida 4, e `T_` ou `D__` encurta uma função como em uma pauta musical. Os colchetes em uma linha `<fn>` são símbolos de acordes literais; escrever funções vazias.

Texto da pontuação . `<tx> rit. </tx>` em sua própria linha vai no primeiro compasso da linha musical acima; `<tx> <m5> a tempo </tx>` nomeia a medida. Dentro de uma linha musical marca aquela batida. Entradas de conjunto como "Tutti", "Solo", "S solo" ou "Chor" são impressas em negrito, e instruções de execução como "cresc.", "dim.", "rit.", "poco a poco cresc." ou "(cresc.)" em itálico.

Pedal . Uma linha `<pd>` contém uma marca por ataque de nota: `P` pressiona o pedal de sustentação naquela nota (escrita novamente enquanto está pressionada, ele muda o pedal), `*` a libera após aquela nota e `-` a deixa como está. `|` pode separar medidas. Em um piano, ambas as mãos compartilham o pedal e é impresso como Ped. colchetes; em uma pauta musical de violão, a mesma linha faz as notas soarem. A reprodução, a exportação do MIDI e a saída do MIDI seguem-no (CC64). Nunca muda as notas. No órgão, cravo e outros teclados sem pedal de sustentação, a linha é mantida, mas oculta e silenciosa.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

Linhas multilinhas. Uma linha de letra, acorde ou pedal fechada com sua própria tag e uma barra pode envolver várias linhas e ser lida como uma linha: `<ly:1> …`… `</ly:1>`, `<ch> …`… `</ch>`, `<pd:rh> …`… `</pd:rh>`. as tags da pauta musical nunca fecham. Uma linha TAB quebra sem uma tag de fechamento: uma linha não marcada diretamente abaixo dela que começa com uma forma TAB continua a mesma linha (seção 11 ).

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
| `\|: … :\|` | Repita uma vez (duas passagens) |
| `:\|*3` | Três passagens no total (2–16) |
| `\|>` … `:\|` | Primeiro final. A segunda finalização segue o sinal de repetição; `>\|` fecha uma segunda finalização mais longa, `>\|\|` com colchete fechado. |
| `%` | Repita a medida anterior, sozinha na sua medida |
| `\|\|` | Medida dupla |
| `<m8><d.c. al fine>` | Salta em uma medida: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Seção A da medida 1. `@[>ABBA]` define a ordem de reprodução. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

Uma nota amarrada (`~`) na primeira nota da segunda finalização continua a nota escrita antes da primeira finalização, não a última nota da primeira finalização. Aqui ambas as terminações contêm o C do segundo compasso:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Sinais de oitava

`<+8>` toca a seguinte música daquela pauta musical uma oitava acima e desenha 8va; `<-8>` uma oitava abaixo com 8vb. `<+0>` retorna ao registro normal. Os sinais substituem-se e nunca se acumulam; eles não têm tag de fechamento.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Articulação e expressão

Uma legenda de frase encerra duas ou mais notas em estrelas únicas. Todas as outras marcas são um prefixo de chave escrito diretamente antes da nota, acorde ou função que marca. Pilha de prefixos: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Escreva | Significado |
| --- | --- |
| `*1_2_ 3*` | frase insultuosa |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, sotaque, marcato, fermata |
| `{ppp}` … `{fff}` | Dinâmica: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dinâmica editorial: reproduz como o normal e imprime entre parênteses |
| `3 {br}4` | Marca de respiração após 3: escreva antes da nota que segue a respiração |
| `3 {cs}4` | Cesura após 3, escrita da mesma maneira |
| `{ap}[531]` | Acorde arpejado |
| `{2}1` `{32}1` | Grace anota antes da nota |
| `{tr}3` | Trillar com o vizinho superior da escala; `{tr#}` / `{trb}` altere-o |
| `{mo}` / `{mo/}` | Mordente superior/inferior |
| `{tm}` `{tm/}` `{tm//}` | Tremolo em 32º, oitavo, décimo sexto |
| `{tn}5` / `{tn/}5` | Virada/virada invertida; `{tn#}` / `{tnb}` alteram o vizinho superior |
| `{cr}1` … `{/cr}4` | Grampo crescente; `{/cr}` fecha antes da nota onde para |
| `{dim}1` … `{/dim}4` | Diminuendo hairpin, fechado da mesma forma |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Dinâmica de destaque em uma nota; `{fp}` continua piano |
| `{fe}0` `{f}0` | Uma fermata ou uma dinâmica em repouso |
| `{ca}4` / `{(ca)}4` | Cortesia acidental, simples ou entre parênteses; o som permanece inalterado |
| `{f0}` … `{f5}` | Número do dedo (0 = corda aberta); em um acorde, um dígito por nota a partir da parte inferior: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Número da string circulada; `{f2}{s3}5` combina ambos |
| `·` `·_` `·'` | Resto invisível: mantém o tempo de uma camada e não imprime nada |

Os acentos tocam mais alto e as notas em staccato têm metade do tempo. Um grampo também termina antes da próxima dinâmica ou grampo de sua parte. Uma dinâmica soa com sua própria voz; uma voz sem dinâmica própria segue as marcas das demais vozes de sua pauta musical. `<groove=swing>` ou `<groove=inegal>` altera o desempenho, não a notação. Swing atrasa cada nota que começa em uma oitava fora do compasso, também após uma nota pontilhada, uma nota amarrada ou uma pausa.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

Faixas . Um fechamento após a última nota transforma `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` ou `{fe}` em um intervalo de cada nota até o fechamento: `{st}1 2 3 4{/st}`. Um prefixo sem fecho próprio ainda marca uma nota. Os intervalos podem cruzar medidas e empilhar: `{st}{ac}1 2{/ac} 3{/st}`. As dinâmicas não têm forma de alcance, pois uma dinâmica dura até a próxima.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

As notas de sinalização são tocadas, mas não cantadas, como uma introdução escrita em uma pauta musical vocal. `{cu}`… `{/cu}` imprime em tamanho normal e `{cu-}`… `{/cu-}` pequeno. Eles tocam piano, Chimera nunca os canta e as linhas das letras os ignoram, então as letras não precisam de `*` para eles. Onde as notas de sinalização se sobrepõem às notas cantadas, escreva-as em outra camada ( `<s.2>` ).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` e `{cs}` pertencem à nota anterior da pauta musical e precisam de uma nota depois delas; eles não mudam o tempo. Uma passagem de coro com palavras de andamento, uma dinâmica editorial, uma respiração, uma cesura e letra acima da pauta musical:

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

`<d>` é uma bateria, `<r>` uma pauta musical de percussão de uma linha. Cada instrumento é uma carta; números 1–9 digite as mesmas letras.

| tonalidade | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Carta | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Som | chutar | armadilha | chimbal fechado | tom baixo | meio tom | tom alto | acidente | passeio | abra o chimbal |

Maiúsculas adicionam acento ( `S` ). `[kx]` bate junto, `(k_s_x_)` é um trio, `{s}s` um golpe de graça, `{tm}s` um rolo e `0` um descanso. `·` mantém uma batida silenciosa sem parar. No `<r>`, `t` é um pandeiro. `<ly:d>` grava pontos como `R L R L`. Outros golpes: caixa fantasma `sb`, cross-stick `s#`, bumbo acústico `k̶`, pedal de chimbal `x̶` e campainha de passeio `r̸`.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tablatura de violão

Uma linha TAB contém cordas e trastes exatos. Uma forma entre colchetes lista as strings da mais baixa (string 6 ) à mais alta (string 1 ); `-` deixa uma string silenciosa, `x` é um ataque silenciado. Os trastes 0–11 são `0123456789AB`; um ponto acima adiciona 12. A duração segue as chaves.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` e `<capo=2>` configuram o instrumento antes do TAB. Na visualização cde os mesmos trastes são escritos com letras ( `{-dcaba}` ). A gramática TAB completa, incluindo alaúdes e cursos emparelhados, está na referência TAB do editor.

Uma linha TAB pode quebrar: uma linha diretamente abaixo dela que começa com uma forma continua a linha sem uma nova tag. Uma chave curta como `{ff}` ou `{2}` no início de uma linha é uma expressão ou prefixo de graça, não uma forma.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Dois pontos acima adicionam 24. Um número antes de uma forma fixa essa nota a essas strings: `<tb:g1> 1{----1-} 3{----5-} |`.

Em uma pauta musical de guitarra, os números dos dedos e das cordas (seção 9) guiam o TAB automático: `{f0}` pede uma corda aberta, `{f1}` – `{f4}` para uma nota com trastes e `{sN}` para a corda N. As posições escritas do TAB não são movidas.

<a id="12-document-options"></a>

## 12. Opções do documento

| Etiqueta | Efeito |
| --- | --- |
| `<voicing=full>` | Voz inteligente: as funções escolhem uma voz suave conduzindo uma frase. As notas superiores e graves escritas permanecem fixas. |
| `<voicing=off>` | Padrão: cada função usa sua voz próxima sob a nota superior. |
| `<fifth=omit>` / `<fifth=keep>` | A voz inteligente pode diminuir a quinta perfeita/mantê-la |
| `<doubling=omit>` / `<doubling=allow>` | Não são permitidas aulas repetidas de tons musicais nas vozes internas/duplas |
| `<third=omit>` | Voz de acordes poderosos |
| `<temperament=just>` | Ajuste de reprodução: `equal` (padrão), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 em Hz, 380–480 (padrão 440) |

Sem essas tags de tom, a voz completa mantém acordes completos. Depois de escrever um deles, escreva `fifth` e `doubling` para que o resultado seja explícito.

<a id="13-typed-and-displayed-forms"></a>

## 13. Notação digitada e exibida

O editor mostra algumas marcas como símbolos de combinação. Ambas as grafias significam a mesma coisa e os arquivos podem usar qualquer uma delas.

| Digitado | Exibido |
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

Um acidente é armazenado como um traço combinado na posição acidental, qualquer que seja a ordem em que foi digitado: `4#9`, `49#` e `4̇#` tornam-se `4̸̇` ; `3b9` torna-se `3̶̇`. Para pesquisar sustenidos ou bemóis em um arquivo salvo, procure o traço (U+ 0338 sustenido, U+ 0336 bemol). O texto colado em formato Unicode composto, como `ḃ` ou `ḅ`, é lido como `b` com o ponto de oitava combinado.

<a id="14-retired-spellings"></a>

## 14. Grafias descontinuadas

Estas formas mais antigas não são gramática; não os escreva. O editor os converte uma vez quando um arquivo antigo é aberto.

| Velho | Atual |
| --- | --- |
| `<title="…">`, `<composer="…">` | `# Title`, `### Composer` |
| `<tab> … </tab>` | `<tb:g1> …` |
| `<C:s1>`, `<L>`, `<s1-ly>` | `<ch:s1>`, `<ly>`, `<ly:s1>` |
| `</+8>`, `</-8>` | `<+0>` |
| `**…**`, `***…***` | `{ac}`, `{st}` antes de cada nota (as estrelas antigas são removidas com um aviso) |
| `:\|x3`, `:\|×3` | `:\|*3` (a forma antiga ainda é reproduzida, mas não foi reescrita) |
| Linhas de comentários `#` | linhas de texto simples |

<a id="15-writing-a-correct-script"></a>

## 15. Como escrever um script correto

Esta seção coleta os erros que as pessoas e os assistentes AI cometem com mais frequência, com a regra que evita cada um deles.

### Em qual oitava um número está

Os números simples `1` – `7` ficam em uma oitava: começa na nota tônica da tonalidade musical igual ou superior ao C médio (C4) e permanece abaixo de C5. `8` e `9` após um número movem-no para baixo ou para cima uma oitava; eles nunca são graus de escala.

| tonalidade | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| A menor ( `<1=Am>` ) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Nenhuma pauta musical altera o registro para você: `1` em `<b>` ou `<lh>` tem o mesmo tom musical que `1` em `<s>`. Escreva o baixo e a mão esquerda com `8` ou `88`. Faixas típicas, em tonalidade - números C: soprano `1` – `59` (C4 – G5), alto `58` – `29` (G3 – D5), tenor `18` – `5` (C3 – G4), baixo `388` – `1` (E2 – C4); piano mão esquerda sobre `188` – `1` (C2 – C4). Os símbolos de acordes escritos em uma pauta musical ( `[C]`, `[Am]` ) soam em torno do meio C em cada pauta musical, portanto, uma mão esquerda ou baixo é escrito com números.

### Contando uma medida

Conte cada compasso em semínimas. Deve ser igual à fórmula de compasso: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Apenas a anacrusis `<m0>` é mais curta.

| medir em 4/4 | Contar |  |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | correto |
| `3- 2 1-` | 2 + 1 + 2 = 5 | uma batida a mais |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | correto |

Em 6/8, uma batida é um quarto pontilhado: `1' 2'`, `1_2_3_ 4_5_6_` e `1--` são compassos completos.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Letras que cabem

Em cada compasso, as sílabas mais `_` e `*` devem ser iguais às notas desse compasso; pausas e a segunda nota de uma nota empatada não tem sílaba. Mantenha as linhas de compasso da música na linha da letra. Coreano, japonês e chinês usam um caractere por nota, separados por espaços.

### Finais

`|>` marca apenas o início do primeiro final, que termina com `:|`. O segundo final começa logo após o sinal de repetição e não tem marca de abertura: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Apenas um segundo final com mais de um compasso precisa de `>|` (ou `>||`) em seu final. Uma nota vinculada à segunda finalização (`~` em sua primeira nota) continua a nota anterior a `|>`.

### Guitarra

Uma linha TAB é toda a parte da guitarra: ela imprime a notação e TAB e soa. Não escreva os mesmos acordes novamente em uma pauta musical `<g>`, ou o violão os tocará duas vezes. Em uma forma, `-` é uma corda que não é tocada e `x` é um golpe percussivo mudo: um acorde D aberto é `{--0232}`, não `{xx0232}`.

### Uma breve lista de verificação

1. Uma linha de configurações com andamento, compasso e tonalidade; tonalidade menor termina em `m`.
2. Cada linha musical começa com sua etiqueta de pauta musical; `<p>`, `<guitar>` e `<drum>` são independentes em sua linha.
3. Cada compasso de cada pauta musical soma-se à fórmula de compasso, e todas as pautas musicais de um sistema têm o mesmo número de compassos.
4. Baixo e mão esquerda usam `8` ou `88`; as vozes mantêm sua ordem e alcance.
5. Na tonalidade menor, `3b`, `6b` e `7b` para o menor natural; `7` apenas para o tom principal.
6. As letras se ajustam às notas medida por medida.
7. Nada da seção 14.

---

Gramática TonalScript © 2026 o projeto TonalScript. Este documento está licenciado sob [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Você pode compartilhá-lo e adaptá-lo, também comercialmente, com atribuição. Os nomes "TonalScript" e "TonalPad" não são licenciados por ela.
