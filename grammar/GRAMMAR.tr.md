# TonalScript dil bilgisi

[İngilizce özgün metin](GRAMMAR.md)

TonalScript müziği düz metinle yazar: melodi, ritim, armoni, şarkı sözleri, akor şeması, gitar tablatürü ve davul. TonalScript dosyası her metin düzenleyicisinde okunur, elle ya da bir yapay zekâ asistanıyla yazılır ve [TonalScript düzenleyicisinde](https://app.tonalscript.com/?lang=tr) nota ve ses olarak açılır.

Bu belge, TonalScript 0.25.19 (Aralık 2026) itibarıyla güncel ve tek dil bilgisidir: Burada anlatılmayan bir yazım TonalScript değildir. `tonalscript` bloğu içindeki bütün tam örnekler TonalScript motoruyla denetlenmiştir.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

İçindekiler: [Belge](#1-document) · [Ses yüksekliği](#2-pitch) · [Ritim](#3-rhythm) · [Akorlar ve armoni](#4-chords-and-harmony) · [Porteler](#5-staves-and-layers) · [Sözler, akorlar ve metin](#6-lyrics-chord-charts-and-score-text) · [Biçim](#7-form-and-repeats) · [Oktav işaretleri](#8-octave-signs) · [İfade](#9-articulation-and-expression) · [Davul](#10-drums-and-percussion) · [Gitar TAB](#11-guitar-tab) · [Seçenekler](#12-document-options) · [Ekranda görünen biçimler](#13-typed-and-displayed-forms) · [Doğru bir betik yazmak](#14-writing-a-correct-script)

<a id="1-document"></a>

## 1. Belge

Bir belge art arda gelen satırlardan oluşur. Etiketler açılı ayraç içinde yazılır: `<tempo=84>`, `<s>`, `<ly>`.

| Satır | Anlamı |
| --- | --- |
| `# Title` | Başlık. `## Subtitle` (alt başlık), `### Composer` (besteci), `#### Lyricist` (söz yazarı), `##### Arranger` (düzenleyen) ve `###### Copyright` (telif hakkı) aynı biçimde çalışır: Yalnızca adı yazın, her satırda tek düzey kullanın. Her düzeyin ilk satırı geçerlidir. |
| `<tempo=84> <4/4> <1=C>` | Ayarlar: dörtlük nota temposu, ölçü birimi ve ton. |
| `<m1>` | 1. ölçüyü ve partisyonda yeni bir sistemi başlatır. `<m2>`, `<m3>` … sonraki ölçüleri başlatır. |
| `<s> 1 2 3 5 \|` | Müzik satırı: önce porte etiketi, sonra notalar. |
| sözcüklerden oluşan başka her satır | Düz metin. Hiçbir zaman çalınmaz ve partisyonda görünmez. |

Etiketsiz bir nota satırı, hemen üstündeki satırın portesini sürdürür. Boş bir satırdan veya sözcüklerden oluşan bir satırdan sonra düz metindir; `<drum>` gibi tek başına duran bir etiketten sonra yazılan notalar da öyledir. Böyle bir satır çalınmaz ve düzenleyici onu bir bildirimde gösterir. Her müzik satırına porte etiketiyle başlayın ve düzyazı paragraflarının içine nota yazmayın.

### Ayarlar

- **Tempo** `<tempo=84>`: dakikadaki dörtlük sayısı, 30–240. Tempo sözcükleri sayıdan önce veya tek başına yazılabilir: `<tempo=Allegro 120>` kalın *Allegro* ile ♩ = 120 basar; `<tempo=Andante mosso>` sözcükleri basar ve geçerli tempoyu korur (parçanın başındaysa 60). Sözcükler bir harfle başlar. Sondaki sayı her zaman tempodur; bu yüzden “Tempo 1” değil, “Tempo I” yazın.
- **Ölçü birimi** `<3/4>`, `<6/8>`: pay 1–16, payda 2, 4, 8 veya 16. `<4/4=C>` dört dörtlük ölçüyü C işaretiyle, `<2/2=C/>` alla breve ölçüyü ¢ işaretiyle basar. İşaret yalnızca basılan görünümü değiştirir.
- **Ton** `<1=C>`, `<1=F#>`, `<1=Bb>`. Minör tonlar `m` ile biter: `<1=Am>`, `<1=C#m>`.

Ölçü etiketinden sonra yazılan ayar, o ölçüden başlayarak bütün portelerde geçerli olur: `<m5><tempo=90><3/4><1=G>`. Böyle bir satırın üstünde boş satır, hemen altında da porte satırı varsa, satır tek başına yazılmış `<m5>` gibi pasajı da o ölçüden başlatır: İlk kez orada yazılan bir ses veya söz satırı, örneğin `<s.2>`, 5. ölçüde başlar. Aynı pasajın satırları arasındaysa yalnızca ayarı değiştirir.

### Eksik ölçü

`<m0>`, gerçek uzunluğuyla yazılan eksik ölçüdür (auftakt). Ardından `<m1>` gelir. Davul satırı `<m1>` ile başlar. Eksik ölçüyü aynı uzunlukta bir susla yazabilir, örneğin `<d> 0_ | x x x x |`. Eksik ölçüde davul vuruşu desteklenmez.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Sayfa sonları

`<page>`, kendisinden sonra yazılan ilk ölçüde yeni bir sayfa başlatır. Etiketi, o ölçünün `<mN>` satırının üstüne ayrı bir satır olarak veya bir satırın içinde ölçüden önce yazın. Yalnızca Paper View, baskı ve PDF’teki sayfa düzenini belirler: Notalar, zamanlama, ölçü numaraları ve çalma aynı kalır. Yeni sayfa her zaman yeni bir sistemle başlar. İlk ölçüden önce veya son ölçüden sonra yazılan `<page>` etkisizdir.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Bir betikte birden çok parça

Müziğin altına yazılan bir `# Title` satırı, müzik yeniden başlıyorsa yeni bir parça açar. Bunun için başlığın altındaki satırların ölçü birimi, tempo veya ton belirlemesi ya da içinde müzik bulunan bir portenin ölçü numarası olmadan veya daha önceki bir ölçü numarasından yeniden yazılması gerekir.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

Üstteki parça bitiş çizgisiyle biter. Yeni parça, kendi `#`–`#####` adlarıyla yeni bir sistemde başlar; tonunu, ölçü birimini ve temposunu yeniden gösterir. `######` ile yazılan telif satırı bütün betiğe aittir. Yeni sayfa için başlığın üstüne `<page>` yazın. `<mN>` bütün betikteki tek bir ölçüyü gösterir, yani numaralar kesintisiz sürer: Düzenleyici sonraki başlığın altına `<mN>` yazar ve üstteki müzik uzayıp kısaldıkça o parçayı yeniden numaralar. Basılı partisyonda ise her parça yeniden 1’den sayılır. Ton, ölçü birimi ve tempo, yeni parça kendininkini yazana kadar geçerli kalır. Tekrarlar, D.C. ve D.S. ile nüanslar hiçbir zaman başka bir parçaya geçmez. Bütün parçalar betiğin portelerini ortak kullanır.

`# ` ile başlayan satır her zaman bir addır, asla açıklama notu değildir. Açıklamaları `#` kullanmadan, düz sözcük satırları olarak yazın.

<a id="2-pitch"></a>

## 2. Ses yüksekliği

### Sayılar: tonun dereceleri

`1`–`7`, tonun kök sesi üzerindeki majör dizinin dereceleridir; `0` sustur. C (do) tonunda `1`, C4 sesidir (orta do).

| Yazım | Anlamı |
| --- | --- |
| `1 2 3 4 5 6 7` | C tonunda: C D E F G A B (do re mi fa sol la si) |
| `19` / `18` | Bir oktav yukarı / aşağı. `199` iki oktav yukarıdır. Eklenen her işaret bir oktav daha kaydırır: `1888` üç oktav aşağıdır. Zıt işaretler birbirini götürür: `198` = `1`. |
| `4#` / `7b` | Yarım ses tiz / pes. `##` ve `bb` kullanılabilir. |
| `0` | Sus |

Aynı sayı nerede yazılırsa yazılsın aynı ses yüksekliğini gösterir: melodide, akorun en üst sesinde veya basında.

**Minör tonlar yazıldığı gibi okunur.** Sayılar, aynı kök üzerindeki majör tonun dereceleri olarak kalır; bu yüzden doğal minör dizi `1 2 3b 4 5 6b 7b` yazılır. La minörde (Am) işaretsiz `3` C♯, `3b` ise C sesidir. Hiçbir derece kendiliğinden pesleştirilmez.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Harfler: nota adları

Düzenleyici aynı müziği sayılar yerine nota adlarıyla da gösterebilir ve bu görünümde düzenlemenize olanak verir (**cde** görünümü). Küçük harfler Alman usulüyle yazılır, `c d e f g a h`: `h` B (si), `hb` ise B♭ (si bemol) demektir. Büyük harfli akor adları uluslararası yazımı korur: `[B]` si majör, `[Bb]` si bemol majördür. İşaretsiz harfler donanıma uyar: La majörde `a h c d e f g`, A B C♯ D E F♯ G♯ seslerini verir. Natürel için `♮`, donanımdan bağımsız diyez veya bemol için `#` ve `b` yazın. `9`/`8` oktav işaretleri ve bütün ritim işaretleri sayılardaki gibi çalışır.

TonalScript dosyaları sayılarla saklanır. Düzenleyici iki görünüm arasında çeviri yapar; görünümü değiştirmek müziği asla değiştirmez. Ekranda hangisini daha kolay okuyorsanız onu seçin, ama dosyaları ve yapay zekâ yanıtlarını sayılarla yazın: Harflerle yazılmış bir düz metin dosyası çalmaz (tek başına `d`, d akoru olarak bile okunur). `{-dcaba}` gibi harfli TAB perdeleri bunun istisnasıdır ve dosyada da aynı biçimde okunur.

<a id="3-rhythm"></a>

## 3. Ritim

İşaretsiz nota dörtlüktür. İşaretler ses yüksekliğinden sonra yazılır.

| Yazım | Anlamı |
| --- | --- |
| `1` | Dörtlük nota |
| `1_` `1__` `1___` | Sekizlik, onaltılık, otuz ikilik. Her `_` değeri yarıya indirir. |
| `1'` | Noktalı: `1'` noktalı dörtlük, `1_'` noktalı sekizliktir. |
| `1-` `1--` `1---` | Her `-` bir dörtlük ekler: ikilik, noktalı ikilik, birlik. |
| `1_ 1_~` | Uzatma bağı: `~`, aynı sesi yineleyen ikinci notaya yazılır. |
| `(1_2_3_)` | Üçleme: iki nota süresinde üç eşit nota. |
| `(!1_2_3_)` | Aynı üçleme, köşeli ayraç ve rakam olmadan basılır. `!` bütün düzensiz bölünmelerde kullanılabilir. |
| `0` `0_` `0-` | Suslar aynı işaretleri alır. |
| `\|` | Ölçü çizgisi. `\|\|` çift çizgidir. |

Bitişik yazılan kısa notalar ortak bir kirişle bağlanır: `1_2_3_4_`. Boşluk yeni bir kiriş grubu başlatır: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Akorlar ve armoni

### Birlikte tınlayan sesler

Köşeli ayraç içindeki notalar birlikte tınlar. Yukarıdan aşağıya veya istediğiniz sırada yazabilirsiniz: `[531]`, C tonunda G E C sesleridir. Ritim işaretleri ayraçtan sonra gelir: `[531]-` ikilik notadır.

### Porte içinde akor simgeleri

`[` işaretinden sonraki büyük harf, tınlayan bir akor simgesidir: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Uluslararası kök adlarını kullanın (B natürel si, Bb si bemoldür). Köşeli ayraç içindeki küçük harfler yalnızca düzenleyicinin cde görünümünde tek tek nota sayılır; dosyada bunları sayılarla yazın (`[531]`). Altılı eklenmiş majör akoru, aynı bas üzerindeki ilgili minör yedili akor olarak yazın: `[C6]` değil, `[Am7/C]`. `CM7`, `C^7`, `Cmin7`, `Cø7` ve `C°7` gibi yaygın yazımlar kabul edilir.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Armonik işlevler

İşlev, bir akoru ton içindeki görevine göre adlandırır. Büyük harf majör, küçük harf minördür. Harfler Alman işlevsel armoni kuramından gelir.

| Yazım | Do majörde (C) |
| --- | --- |
| `T` `S` `D` | Tonik C, subdominant F, dominant G (majör) |
| `t` `s` `d` | Do minör, fa minör, sol minör (Cm, Fm, Gm) |
| `DD` / `SS` | Dominantın dominantı (re majör, D) / subdominantın subdominantı (si bemol majör, B♭) |
| `Tp` `Sp` `Dp` | İlgili minör akorlar (*Parallelklang*): la minör, re minör, mi minör (Am, Dm, Em) |
| `TP` | La majör (A) |
| `Tg` `Dg` | Karşıt akorlar (*Gegenklang*): mi minör, si minör (Em, Bm) |
| `N` / `n` | Yarım ses yukarısı: re bemol majör / re bemol minör (D♭ / D♭m) |
| `Dv` | Eksilmiş: B D F |
| `Dvv` | Eksilmiş yedili: B D F A♭. `DV` aynı akordur. |

İlk harften sonraki her harf akoru şöyle değiştirir:

| Harf | Majör akordan | Minör akordan |
| --- | --- | --- |
| `p` / `P` | kök küçük üçlü aşağı | kök küçük üçlü yukarı |
| `g` / `G` | kök büyük üçlü yukarı | kök büyük üçlü aşağı |
| `N` / `n` | kök yarım ses yukarı | kök yarım ses yukarı |
| `v` | kök büyük üçlü yukarı, eksilmiş | aynı kök, eksilmiş |
| `v` sonrası `v` | eksilmiş yediliyi ekler | |

Büyük yazılan ilişki harfi majör, küçük yazılan minör akor verir. Kurallar:

- Bir işlev yazımında `v` dışında en çok üç harf bulunur.
- Yalnızca `DD` ve `SS` harf yineler. Bundan sonra gelen her `T`, `S` veya `D` yeni bir akor başlatır: `TSD` üç akordur, yani `T S D`.
- İlişki harfleri yinelenmez: `Tpp` bir akor değildir.
- Ritim işlev yazımından sonra gelir: `T_` sekizlik bir akor, `T_S_D_` üç sekizlik akordur.

**Renk ve yedililer** işlev yazımından sonra gelir:

| Yazım | C üzerindeki akor |
| --- | --- |
| `T'` / `T"` | Yedili akor C E G B♭ (C7) / majör yedili C E G B (Cmaj7) |
| `T~` | Asılı dörtlü C F G (sus4) |
| `T9` | Asılı ikili C D G (sus2) |
| `T99` | Artmış C E G♯ |
| `T8` / `T88` | Drop 2 / drop 3 ses dağılımı |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–İşlev–Bas (SFB)

İşlevden önceki sayı **en üst sestir**; akor onun altına kurulur. İşlevden sonraki sayı **bastır**. Bası yazmak yerine, sona konan bir bas işaretiyle çevrim seçebilirsiniz.

| Yazım | C tonunda sonuç |
| --- | --- |
| `5T` | Üstte G bulunan do majör: G E C |
| `19T` | Üstte C5: C5 G4 E4 |
| `5T1.` | Üstte G, basta yazılı C4 |
| `19T18.` | C3 üzerinde C5 G4 E4 |
| `T.` `T,` `T:` `T;` | Basta kök, üçlü, beşli, yedili |
| `T/` `T\` | Basta ikili, dörtlü |

Bas işareti, bas sesini akorun altındaki en yakın bölgeye yerleştirir. Bir akorda en çok dört ses tınlar.

Yalın üç sesli akorun dışındaki bir üst ses akoru tamamlar: `4T` asılı dörtlüdür (C F G), `7T` majör yediliyi ekler, `6T` 6. derece akorunu çalar (la minör, yazımı `6Tp`), `2T` ise üçlüyü korur ve dokuzlu ekler (C E G D). Açıkça yazılan işaretler önceliklidir: `2T9` asılı ikilidir.

Armoni ilk üst ses kadar sürer; üst ses yoksa ilk bas sesi kadar, o da yoksa işlevin kendi ritmi kadar sürer (belirtilmemişse dörtlük).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Porteler ve sesler

| Etiket | Porte |
| --- | --- |
| `<1>` `<2>` `<3>` | Genel porteler, sol anahtarı, numara sırasıyla |
| `<s>` `<a>` `<t>` `<b>` | Soprano, alto, tenor (bir oktav pes tınlayan sol anahtarı, 8vb), bas |
| `<p>`, ardından `<rh>` ve `<lh>` | Sağ ve sol eliyle çift porteli piyano |
| `<g>` | TAB’lı gitar portesi |
| `<d>` / `<r>` | Davul seti / tek çizgili vurmalı portesi |

Harften sonraki sayı aynı türden başka bir porteyi gösterir (`<s2>`, `<rh2>`). Nokta, aynı porteye bağımsız bir ses (parti) ekler: `<s.2>`, `<rh.2>`. Ayrı bir satıra yazılan çalgı etiketleri tınıyı seçer: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` ve başkaları. `<g>` portesinde çalgı; adı, anahtarı, TAB akordunu ve TAB biçimini de belirler: `<g> <lute>` Fransız harflerini, `<g> <theorbo>` İtalyan rakamlarını gösterir; `<g> <cello>` gibi bir ezgi çalgısında TAB yoktur.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### İki el

Klavyeli çalgının iki eli (`<rh>` ve `<lh>`) kendiliğinden eşleşir. Bu, iki elle çalınan her çalgıda aynıdır: piyano, elektrikli piyano, org, klavsen ve ötekiler. Bir ele notaları, öbür ele yalın işlevleri yazın. Yalın işlevin yazılı üst sesi ve yazılı bası yoktur.

Sol eldeki işlev, sağ eldeki notanın altında durur. Sol el, tek elle basılabilecek bir akor çalar: bas bölgesinde (yaklaşık E2–D3) bası ve onun hemen üstünde iki iç sesi; hepsi sağ elin notasının altındadır.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Burada sol el B4’ün altında G2 D3 G3, A4’ün altında C3 E3 G3, G4’ün altında D3 F♯3 A3 ve F♯4’ün altında G2 D3 B3 çalar. F♯4 bir geçit sesidir: Akor yalın tonik olarak kalır.

Sağ eldeki işlev, sol eldeki notanın üstünde durur. Çevrimi o bas sesi belirler (kök, üçlü, beşli veya yedili; başka bir ses kök durumunu korur). Sağ el F3’ten yukarıda, dar konumda üç üst ses çalar; bası yalnızca sol el çalar.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Burada ikinci `T`, E3’ün üstündedir ve `T,` olur. Yedilisinin (G altında F) üstündeki `D`, V⁴₂ olarak okunur.

- Üst sesin altında, bas işareti olmayan işlev kök durumundadır. Bas işareti veya yazılı bas sayısı yine bası belirler. Akor sesi olmayan bir üst ses (geçit sesi) yalnızca ses bölgesini belirler.
- Öbür elin sustuğu yerde akor pes bölgede kalır ve bütün akor seslerini kendisi çalar.
- Sesler numaralarına göre eşleşir (`<rh.2>` ile `<lh.2>`). Öbür elde o numaralı ses yoksa onun ilk sesi kullanılır. İki elde de işlev yazılıysa eşleşme olmaz.
- Yazılı üst sesler, yazılı baslar, bas işaretleri ve köşeli ayraçlı akorlar tam yazıldığı gibi kalır.

Akıllı ses dağılımı (`<voicing=full>`) bas üzerindeki ses dağılımları arasından yine seçim yapar. Akıllı ses dağılımı `<doubling=omit>` ile birlikte kullanıldığında üst sesler bas notasının ses sınıfını yinelemez, bu yüzden basla hiçbir zaman oktav yürüyüşü yapmaz: Üç sesli akor öbür iki sesini korur (kök bas üzerinde üçlü ve beşli). `<fifth=omit>` ise beşliyi yalnızca geriye iki üst ses kalıyorsa atar, yedili akorda olduğu gibi (üçlü ve yedili).

Akor adları her yerde aynı kurala uyar: Başka bir portenin bası, yazılı akorun yedilisiyse analiz yedili akoru okur. Akıllı ses dağılımı akorun beşlisini attığında da bu geçerlidir.

### Öbür porteler: `bass=` ve `top=`

Tek bir çalgının iki eli olmayan porteler hiçbir zaman kendiliğinden eşleşmez: koro sesleri, numaralı porteler, gitar sesleri. Bunlarda izlenecek sesin adını etikete yazın. `bass=`, her yalın işlevi adı verilen seste tınlayan notanın üstüne koyar, sağ elin sol elin üstünde durması gibi. `top=`, onu adı verilen seste tınlayan notanın altına koyar, sol elin sağ elin altında durması gibi.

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

Bu özelliği bir kez yazın; aynı sesin sonraki satırlarında yalın etiketi kullanın. Bir ses ya `bass=` ya da `top=` alır. İki el arasında bu özellik yalnızca kendiliğinden kurulandan farklı bir eşleşme için gerekir.

Her porte kendi zaman çizgisini sürdürür. Ölçü etiketleri porteleri hizalar: Her portenin ikinci ölçüsünden önce `<m2>` yazın veya o sistemin portelerinden önce tek başına bir `<m2>` satırı koyun.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Şarkı sözleri, akor şemaları ve partisyon metni

Veri satırları, ait oldukları portenin ardından gelir. `:` işaretinden sonraki ad, porteyi açıkça belirtir.

| Satır | Anlamı |
| --- | --- |
| `<ly> …` | Şarkı sözleri, her notaya bir hece. `<ly:s>` sopranoya aittir, `<ly2:s>` ikinci kıtadır. `<ly^:s>` satırı portenin üstüne basar. |
| `<ch> …` | Portenin üstünde gösterilen akor simgeleri. Sessizdir. |
| `<fn> …` | En alttaki portenin altında Romen rakamlarıyla gösterilen işlevler. Sessizdir. |
| `<tx> … </tx>` | Partisyondaki metin, tek satırda. |
| `<pd> …` | Uzatma pedalı (piyano) veya tınlamaya bırakma (gitar), her notaya bir işaret. Sessiz veridir. |
| `<tb:g1> …` | `g1` portesinin gitar TAB satırı (11. bölüm). |

**Şarkı sözleri.** Heceleri boşlukla ayırın ve müziğin ölçü çizgilerini koruyun. Hecenin sonundaki kısa çizgi sözcüğü birleştirir (`Morn- ing`), `_` önceki heceyi sonraki nota boyunca uzatır, `*` bir notayı atlar. Kıtadan sonraki `^` (`<ly^:s>`, `<ly2^:s.2>`) o satırı portenin üstüne basar; örneğin koroyla aynı porteyi paylaşan bir solo için.

**Birden çok kıta.** `<ly:s>` altındaki `<ly2:s>` ikinci kıta, `<ly3:s>` üçüncü kıtadır. Birden çok kıtası olan notalar kendiliğinden tekrarlanır (7. bölüm). Ayar satırına yazılan `<lyric-repeat=off>` bunu kapatır: Bütün kıtalar yine basılır, yazdığınız tekrarlar sayısını korur.

**Akor şemaları.** Yalnızca akorlardan oluşan ölçüde akorlar ölçüyü eşit böler: 4/4’te `[C] [G]`, G akorunu 3. vuruşa koyar. Ölçüde uzatma, sus veya ritim işareti varsa akorlar nota ritmine uyar: İşaretsiz akor dörtlüktür, her `-` onu bir dörtlük uzatır, `0` dörtlük sustur. Buna göre `[C] - - [G]`, G akorunu 4. vuruşa koyar. `·`, akoru kendi vuruşunda gizler. `<ch>` satırı yalnızca yazıdır; akorları duymak için onları bir porteye yazın.

**Satırlardaki ölçü çizgileri.** Söz, akor, işlev ve pedal satırları, müziklerinin ölçü çizgilerini yineler. `|`, `||`, `|]`, `|:`, `:|`, `:|*3`, `|>` ve `>|` orada birer ölçü çizgisi sayılır; sözlerde bir sözcüğe bitişik olsalar bile. Tekrarları ve dolapları yalnızca müzik satırı belirler. Sözcüğün içinde çizgi basmak için sözcüğü tırnak içine alın: `"a|b"`. Söz satırındaki boş ölçü hiçbir notayı atlamaz: Hecesi olmayan her nota için `*` yazın.

**Şemada işlevler.** `<fn> T | D' T |`, C tonunda I, V⁷, I yazar. `<fn>` satırında `D` dominant demektir; `<ch>` satırında ise `D`, re majör akorudur. `<fn>` satırı akor satırıyla aynı ritme uyar: `<fn> T - - D |`, I’i 1. vuruşa, V’i 4. vuruşa koyar; `T_` veya `D__` işlevi portedeki gibi kısaltır. `<fn>` satırında köşeli ayraçlar gerçek akor simgeleridir; işlevleri ayraçsız yazın.

**Partisyon metni.** Ayrı bir satırdaki `<tx> rit. </tx>`, üstündeki müzik satırının ilk ölçüsüne yerleşir; `<tx> <m5> a tempo </tx>` ölçüyü belirtir. Müzik satırının içinde yazılırsa o vuruşu işaretler. “Tutti”, “Solo”, “S solo” veya “Chor” gibi topluluk girişleri kalın, “cresc.”, “dim.”, “rit.”, “poco a poco cresc.” veya “(cresc.)” gibi yorum terimleri italik basılır.

**Pedal.** `<pd>` satırında çalınan her nota için bir işaret bulunur: `P` o notada uzatma pedalına basar (pedal basılıyken yeniden yazılırsa pedalı tazeler), `*` o notadan sonra pedalı bırakır, `-` olduğu gibi bırakır. `|` ölçüleri ayırabilir. Piyanoda iki el pedalı ortak kullanır ve pedal, Ped. ayraçlarıyla basılır; gitar portesinde aynı satır notaları tınlamaya bırakır. Çalma, MIDI dışa aktarımı ve MIDI çıkışı buna uyar (CC64). Notaları asla değiştirmez. Org, klavsen ve uzatma pedalı olmayan öbür klavyeli çalgılarda satır saklanır, ama görünmez ve duyulmaz.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Birden çok satıra yayılan satırlar.** Kendi etiketi ve eğik çizgiyle kapatılan söz, akor veya pedal satırı birkaç satıra yayılabilir ve tek satır olarak okunur: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Porte etiketleri asla kapatılmaz. TAB satırı kapanış etiketi olmadan sürer: Hemen altında yer alan ve bir TAB kalıbıyla başlayan etiketsiz satır aynı satırın devamıdır (11. bölüm).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Biçim ve tekrarlar

| Yazım | Anlamı |
| --- | --- |
| `\|: … :\|` | Bir kez tekrar (toplam iki çalış) |
| `:\|*3` | Toplam üç çalış (2–16) |
| `\|>` … `:\|` | Birinci dolap. İkinci dolap tekrar işaretinden sonra gelir. `>\|` daha uzun bir ikinci dolabı bitirir, `>\|\|` ise kapalı köşeyle bitirir. |
| `%` | Önceki ölçüyü yineler, ölçüsünde tek başına durur; davul satırlarında da geçerlidir |
| `\|\|` | Çift çizgi |
| `\|]` | Bitiş çizgisi |
| `<m8><d.c. al fine>` | Bir ölçüdeki atlamalar: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | 1. ölçüden başlayan A bölümü. `@[>ABBA]` çalma sırasını belirler. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Kıta tekrarı.** Şarkının her sesinde otomatik tekrar, bir notada iki veya daha çok kıta bulunan ilk ölçüden bu tür son ölçüye kadar sürer; aradaki bütün ölçüler de buna dahildir. Farklı seslerdeki bu bölümler çakışırsa tek bir tekrarı paylaşır. Tek bir notadaki en yüksek kıta sayısı, kaç kez çalınacağını belirler (en çok 16). Yazılmış bir tekrar, başka bir ölçü aralığıyla çakıştığında önceliklidir. Aynı aralıkta büyük olan sayı geçerlidir; ancak birinci ve ikinci dolap varsa yazılan sayı korunur. Burada müzik, her kıta için bir kez olmak üzere iki kez çalınır:

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

İkinci dolabın ilk notasındaki uzatma bağı (`~`), birinci dolabın son notasını değil, birinci dolaptan önce yazılan notayı sürdürür. Burada iki dolap da ikinci ölçüdeki C sesini uzatır:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Oktav işaretleri

`<+8>`, o portenin sonraki müziğini bir oktav tiz çalar ve 8va çizer; `<-8>` bir oktav pes çalar ve 8vb çizer. `<+0>` olağan bölgeye döndürür. Her işaret öncekinin yerini alır, işaretler asla üst üste eklenmez ve kapanış etiketleri yoktur.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Artikülasyon ve ifade

Legato bağı, iki veya daha çok notayı tek yıldızlar arasına alır. Öteki bütün işaretler süslü ayraç içinde, ait oldukları notanın, akorun veya işlevin hemen önüne yazılır. Bu ön işaretler art arda eklenebilir: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Yazım | Anlamı |
| --- | --- |
| `*1_2_ 3*` | Legato bağı |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, aksan, marcato, puandorg (fermata) |
| `{ppp}` … `{fff}` | Nüanslar: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Editör nüansı: ayraçsız olanı gibi çalınır, ayraç içinde basılır |
| `3 {br}4` | 3’ten sonra nefes işareti: nefesin ardından gelen notanın önüne yazın |
| `3 {cs}4` | 3’ten sonra sezür (caesura), aynı biçimde yazılır |
| `{ap}[531]` | Arpejlenen akor |
| `{2}1` `{32}1` | Notadan önce çarpma notaları |
| `*{2}3*` | Çarpma notasından ana notaya bağ; yıldızlar yalnızca bu iki notayı içine alır |
| `{tr}3` | Dizideki üst komşu sesle tril; `{tr#}` / `{trb}` bu sesi değiştirir |
| `{mo}` / `{mo/}` | Üst / alt mordan |
| `{tm}` `{tm/}` `{tm//}` | Otuz ikilik, sekizlik, onaltılık tremolo |
| `{tn}5` / `{tn/}5` | Grupetto / ters grupetto; `{tn#}` / `{tnb}` üst komşu sesi değiştirir |
| `{cr}1` … `{/cr}4` | Crescendo çatalı; `{/cr}` çatalı bittiği notanın önünde kapatır |
| `{dim}1` … `{/dim}4` | Diminuendo çatalı, aynı biçimde kapatılır |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Tek notada aksanlı nüanslar; `{fp}` sonrasında piano sürer |
| `{fe}0` `{f}0` | Sus üzerinde puandorg veya nüans |
| `{ca}4` / `{(ca)}4` | Hatırlatma amaçlı değiştirme işareti, ayraçsız veya ayraç içinde; ses değişmez |
| `{f0}` … `{f5}` | Parmak numarası (0 = boş tel); akorda her notaya alttan başlayarak bir rakam: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Daire içinde tel numarası; `{f2}{s3}5` ikisini birleştirir |
| `·` `·_` `·'` | Görünmez sus: sesin zamanını korur, hiçbir şey basmaz, üçleme gibi grupların içinde de kullanılır: `(1_·_3_)` |

Aksanlı notalar daha güçlü, staccato notalar yarı uzunlukta çalınır. Solo yaylılar, tahta ve bakır üflemeliler ikisini de gerçek çalıcılar gibi biçimlendirir: Staccato nota birden yükselip hemen söner, aksan güçlü başlayıp yatışır. Çatal, kendi partisindeki bir sonraki nüanstan veya çataldan önce de biter. Nüans kendi sesinde geçerlidir; kendine ait nüansı olmayan ses, portesindeki öbür seslerin işaretlerine uyar. `<groove=swing>` veya `<groove=inegal>` notayı değil, çalınışı değiştirir. Swing, zayıf zamandaki sekizlikte başlayan her notayı geciktirir; noktalı notadan, uzatma bağından veya sustan sonra da.

cde görünümünde tamamlanmış bir işaret, çarpma notasından önce gelir: `{f}g` forte çalınan sol demektir. Çarpma notası fa `{f_}g` olarak yazılır.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Klavye için diğer işaretler.** Bu işaretler basılı klavye notalarından gelir. Süslemeler tonun seslerini kullanır ve yazılan notanın süresine sığar.

| Yazım | Anlamı (örnek sesler Do majörde) |
| --- | --- |
| `{mo~}5` | Uzun üst mordan: G A G A G |
| `{mo+}5` | Aşağıdan biten üst mordan: G A G F G |
| `{upprall}5` | Alt komşu sesten başlar, sonra iki kez yukarıdan gelir: F G A G A G |
| `{upmordent}5` | Aynısı, sonunda aşağıdan bir çıkış daha: F G A G A G F G |
| `{downprall}5` | Yukarıdan başlar, alt komşu sesten geçer: A G F G A G |
| `{downmordent}5` | Aynısı, sonunda aşağıdan bir çıkış daha: A G F G A G F G |
| `{prallmordent}5` | İki kez yukarıdan, sonra bir kez aşağıdan: A G A G F G |
| `{downprall+}5` | Alt komşu sesi yarım ses tizleştirilmiş `{downprall}`: A G F♯ G A G |
| `{prallmordent+}5` | İki komşu sesi de yarım ses tizleştirilmiş `{prallmordent}`: A♯ G A♯ G F♯ G |
| `{mordentturn}5` | Alt mordan, ardından gecikmeli grupetto |
| `5 {lateturn+}5~` | Uzatma bağıyla bağlı notada grupetto: nota sürenin ilk üçte birinde tutulur, sonra iki komşu ses de yarım ses tizleştirilerek grupetto çalınır |
| `{ap+}[531]` | İki el boyunca en pes sesten en tiz sese tek bir arpej; her iki elin akoruna da yazılır |
| `{lowerstaff}58` | `<rh>` içinde: notayı sol el portesine basar. Notayı yine sağ el çalar. |
| `:\|{fe}` | Klavye partisinde tekrar çizgisinin üstüne ve altına puandorg basar. Yalnızca basılır; hiçbir nota uzamaz. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Aralıklar.** Son notadan sonra konan kapanış işareti `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` veya `{fe}` işaretini, oraya kadarki bütün notaları kapsayan bir aralığa dönüştürür: `{st}1 2 3 4{/st}`. Kendi kapanışı olmayan ön işaret yine tek notayı işaretler. Aralıklar ölçü çizgisini aşabilir ve üst üste gelebilir: `{st}{ac}1 2{/ac} 3{/st}`. Nüansların aralık biçimi yoktur, çünkü bir nüans bir sonrakine kadar sürer.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

**Kılavuz notalar** çalınır ama söylenmez; örneğin vokal portesine yazılan bir giriş. `{cu}` … `{/cu}` bunları olağan boyda, `{cu-}` … `{/cu-}` küçük basar. Piyanoyla çalınırlar, Chimera onları asla söylemez ve söz satırları onları atlar; bu yüzden sözlerde bunlar için `*` gerekmez. Kılavuz notalar söylenen notalarla aynı zamana denk geliyorsa onları başka bir sese yazın (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` ve `{cs}`, portedeki önceki notaya aittir ve arkalarından bir nota gelmesi gerekir. Zamanlamayı değiştirmezler. Tempo sözcükleri, editör nüansı, nefes işareti, sezür ve portenin üstünde sözler içeren bir koro pasajı:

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

## 10. Davul ve vurmalılar

`<d>` davul seti, `<r>` tek çizgili vurmalı portesidir. `<d>` üzerinde her çalgı bir harftir; 1–9 sayıları aynı harfleri yazar.

| Tuş | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Harf | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Ses | bas davul (kick) | trampet | kapalı hi-hat | alçak tom | orta tom | yüksek tom | crash zili | ride zili | açık hi-hat |

Büyük harf aksan ekler (`S`). `[kx]` birlikte vuruştur, `(k_s_x_)` üçleme, `{s}s` çarpma vuruşu, `{tm}s` trampet tremolosu (roll) ve `0` sustur. `·` bir vuruşu sus çizmeden sessiz bırakır. `<ly:d>`, `R L R L` gibi el sırasını yazar. Öbür vuruşlar: `sb` trampette hayalet nota, `s#` cross-stick, `kb` akustik bas davul, `xb` pedalla hi-hat, `r#` ride zilinin göbeği, `c#` splash zili ve `rb` China zili.

`<r>` üzerinde sayılar vurmalı çalgılardır. Sayıdan sonra gelen `b` veya `#` başka bir ses verir:

| Sayı | tek başına | `b` ile | `#` ile |
| --- | --- | --- | --- |
| `1` | marakas | kabasa | vibraslap |
| `2` | inek çanı | pes agogo | tiz agogo |
| `3` | açık üçgen | susturulmuş üçgen | pes konga |
| `4` | tiz bongo | pes bongo | açık tiz konga |
| `5` | kısa güiro | susturulmuş tiz konga | uzun güiro |
| `6` | tiz tahta blok | pes tahta blok | tiz timbal |
| `7` | el çırpma | kısa düdük | uzun düdük |
| `8` | klaves | susturulmuş kuika | pes timbal |
| `9` | tef | susturulmuş tef | açık kuika |

Davul setinin harfleri `<r>` üzerinde de geçerlidir ve orada `t` teftir. `<d>` üzerinde bir vurmalı çalgı, süslü ayraç içinde adıyla yazılır: `{claves}`, `{hi-bongo}` veya `{hand-clap}` gibi.

**Çalış işaretleri.** İki satır da `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` ile 9. bölümdeki nüansları, çatalları ve aralıkları kabul eder: `{mf}c--- | {f}c--- |` veya `{st}1 2{/st} {ac}8 {fe}0 |`. Aksan aynı sesi güçlendirir. Deyim bağları ve `{tr}` gibi perdeli süslemeler burada kullanılmaz.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

<a id="11-guitar-tab"></a>

## 11. Gitar TAB

TAB satırı kesin tel ve perdeleri içerir. Süslü ayraç içindeki kalıp, telleri en pesten (6. tel) en tize (1. tel) sıralar. `-` teli sessiz bırakır, `x` susturulmuş vuruştur. 0–11 arasındaki perdeler `0123456789AB` ile yazılır; üstteki nokta 12 ekler.

Kalıptan sonra `_` veya `__` yazın. Script, çalınan her perdenin ve susturulmuş her `x` işaretinin altına bir veya iki çizgi koyar. Örneğin `{-3----}_`, `{-3̲----}` olur; `{0--23-}__` ise `{0̳--2̳3̳-}` olur. Noktalı sekizlik için `_'` yazın. Kesme işareti, `{-3̲----}'` veya `{-3̲2̲0̲1̲0̲}'` örneğindeki gibi kapanış ayracından sonra bir kez yazılır. Noktalı dörtlük `{x32010}'` biçiminde yazılır. Süreyi uzatan `-`, `{x32010}'-` örneğindeki gibi en sonda durur.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` ve `<capo=2>`, TAB’dan önce çalgıyı ayarlar. cde görünümünde aynı perdeler harflerle yazılır (`{-dcaba}`). Lavtalar ve çift tel grupları dahil bütün TAB dil bilgisi, düzenleyicinin TAB başvuru sayfasındadır.

TAB satırı birkaç satıra yayılabilir: Hemen altında yer alan ve bir kalıpla başlayan satır, yeni etiket olmadan devam eder. Satır başındaki `{ff}` veya `{2}` gibi kısa bir ayraç, ifade işareti veya çarpma ön işaretidir, kalıp değildir.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Üstteki iki nokta 24 ekler. Kalıptan önceki sayı, o notayı belirtilen tellere sabitler: `<tb:g1> 1{----1-} 3{----5-} |`.

Gitar portesinde parmak ve tel numaraları (9. bölüm) otomatik TAB’ı yönlendirir: `{f0}` boş tel, `{f1}`–`{f4}` basılan bir nota, `{sN}` ise N numaralı teli ister. Yazılı TAB konumları taşınmaz.

<a id="12-document-options"></a>

## 12. Belge seçenekleri

| Etiket | Etkisi |
| --- | --- |
| `<voicing=full>` | Akıllı ses dağılımı: İşlevler bütün cümle boyunca akıcı bir ses yürüyüşü seçer. Yazılı üst ve bas notaları sabit kalır. |
| `<voicing=off>` | Varsayılan: Her işlev, üst sesinin altında dar ses dağılımını kullanır. Dört ses bütün notaları taşıyamazsa önce tam beşli, sonra yedili akorun kökü atılır. Üçlü ve yedili kalır, bir bildirim eksik nota olduğunu söyler. |
| `<fifth=omit>` / `<fifth=keep>` | Akıllı ses dağılımı tam beşliyi atabilir / korur |
| `<doubling=omit>` / `<doubling=allow>` | İç seslerde yinelenen ses sınıfı olmaz / katlamalara izin verilir |
| `<third=omit>` | Power akor ses dağılımı |
| `<temperament=just>` | Çalma akordu: `equal` (varsayılan), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | Hz olarak A4, 380–480 (varsayılan 440) |

Beşli, katlama ve üçlü etiketlerinden hiçbiri yoksa akıllı ses dağılımı akorları eksiksiz tutar. Bunlardan birini yazdığınızda sonuç açık olsun diye hem `fifth` hem `doubling` etiketini yazın.

<a id="13-typed-and-displayed-forms"></a>

## 13. Yazılan ve gösterilen biçimler

Düzenleyici bazı işaretleri birleşen simgeler olarak gösterir. İki yazım aynı anlama gelir ve dosyalarda ikisi de kullanılabilir.

| Yazılan | Gösterilen |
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

Değiştirme işareti hangi sırayla yazılırsa yazılsın, kendi yerinde tek bir birleşen çizgi olarak saklanır: `4#9`, `49#` ve `4̇#` hepsi `4̸̇` olur; `3b9` ise `3̶̇` olur. Kayıtlı bir dosyada diyez veya bemol aramak için çizgiyi arayın (U+0338 diyez, U+0336 bemol). `ḃ` veya `ḅ` gibi birleşik Unicode biçiminde yapıştırılan metin, birleşen oktav noktalı `b` olarak okunur.

<a id="14-writing-a-correct-script"></a>

## 14. Doğru bir betik yazmak

Bu bölüm, insanların ve yapay zekâ asistanlarının en sık yaptığı yanlışları, her birini önleyen kuralla birlikte toplar.

### Bir sayı hangi oktavdadır

İşaretsiz `1`–`7` sayıları tek bir oktavın içindedir. Bu oktav tonun kök sesinden başlar; kök ses orta do (C4) veya onun üstünde, C5’in altındadır. Sayıdan sonraki `8` ve `9` onu bir oktav aşağı veya yukarı taşır; bunlar asla derece değildir.

| Ton | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| La minör (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Hiçbir porte ses bölgesini sizin yerinize kaydırmaz: `<b>` veya `<lh>` üzerindeki `1`, `<s>` üzerindeki `1` ile aynı sestir. Bası ve sol eli `8` veya `88` ile yazın. C tonundaki sayılarla olağan ses genişlikleri: soprano `1`–`59` (C4–G5), alto `58`–`29` (G3–D5), tenor `18`–`5` (C3–G4), bas `388`–`1` (E2–C4), piyanoda sol el yaklaşık `188`–`1` (C2–C4). Porteye yazılan akor simgeleri (`[C]`, `[Am]`) her portede orta do çevresinde tınlar; bu yüzden sol el veya bas sayılarla yazılır.

### Bir ölçüyü saymak

Her ölçüyü dörtlük notalarla sayın. Toplam, ölçü birimine eşit olmalıdır: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Yalnızca eksik ölçü `<m0>` daha kısadır.

| 4/4’lük ölçü | Sayım | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | doğru |
| `3- 2 1-` | 2 + 1 + 2 = 5 | bir vuruş fazla |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | doğru |

6/8’de bir vuruş noktalı dörtlüktür: `1' 2'`, `1_2_3_ 4_5_6_` ve `1--` tam ölçülerdir.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Notalara uyan sözler

Her ölçüde hecelerin, `_` ve `*` işaretlerinin toplamı o ölçüdeki nota sayısına eşit olmalıdır. Suslar ve uzatma bağının ikinci notası hece almaz. Söz satırında müziğin ölçü çizgilerini koruyun. Korece, Japonca ve Çincede her notaya, boşlukla ayrılmış bir karakter yazılır.

### Dolaplar

`|>` yalnızca birinci dolabın başlangıcını gösterir; birinci dolap `:|` ile kapanır. İkinci dolap bu tekrar işaretinin hemen ardından başlar ve açılış işareti yoktur: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Yalnızca bir ölçüden uzun ikinci dolabın sonunda `>|` (veya `>||`) gerekir. İkinci dolaba giren uzatma bağı (ilk notasındaki `~`), `|>` işaretinden önceki notayı sürdürür.

### Gitar

TAB satırı gitar partisinin tamamıdır: Nota ve TAB basar, ayrıca çalınır. Aynı akorları bir `<g>` porte satırına yeniden yazmayın; yoksa gitar onları iki kez çalar. Kalıpta `-` çalınmayan teldir, `x` ise susturulmuş, vurmalı bir vuruştur: Açık D akoru (re majör) `{--0232}` yazılır, `{xx0232}` değil.

### Kısa denetim listesi

1. Tempo, ölçü birimi ve ton içeren bir ayar satırı var; minör tonlar `m` ile bitiyor.
2. Her müzik satırı porte etiketiyle başlıyor; `<p>`, `<guitar>` ve `<drum>` kendi satırlarında tek başına.
3. Her portenin her ölçüsü ölçü birimini dolduruyor ve bir sistemin bütün portelerinde aynı sayıda ölçü var.
4. Bas ve sol el `8` veya `88` kullanıyor; sesler sıralarını ve genişliklerini koruyor.
5. Minör tonlarda doğal minör için `3b`, `6b` ve `7b`; `7` yalnızca yeden ses (sansibl) için.
6. Sözler ölçü ölçü notalara uyuyor.

---

TonalScript dil bilgisi © 2026 TonalScript projesi. Bu belge [Creative Commons Atıf 4.0 Uluslararası (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) lisansıyla sunulur. Kaynak göstererek, ticari amaçla da olsa paylaşabilir ve uyarlayabilirsiniz. “TonalScript” ve “TonalPad” adları bu lisansın kapsamında değildir.
