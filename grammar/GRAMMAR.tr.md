# TonalScript sözdizimi

TonalScript müziği düz metin olarak yazar: melodi, ritim, armoni, şarkı sözleri, akor çizelgeleri, gitar TAB ve davullar. TonalScript dosyası herhangi bir metin düzenleyicide okunabilir, elle veya bir AI asistanı tarafından yazılabilir ve [TonalScript düzenleyicisi](https://app.tonalscript.com)'te nota ve ses olarak açılabilir.

Bu kılavuz, TonalScript 0.20’de (Aralık 2026) uygulanan **sözdizimi 1.0** sürümünü açıklar. `tonalscript` bloklarındaki tüm eksiksiz örnekler TonalScript motoruyla denetlenmiştir.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

İçindekiler: [Belge](#1-document) · [Ses perdesi](#2-pitch) · [Ritim](#3-rhythm) · [Akorlar ve armoni](#4-chords-and-harmony) · [Dizekler ve katmanlar](#5-staves-and-layers) · [Şarkı sözleri, akor sembolleri ve nota metni](#6-lyrics-chord-charts-and-score-text) · [Biçim ve tekrarlar](#7-form-and-repeats) · [Oktav işaretleri](#8-octave-signs) · [Artikülasyon ve ifade](#9-articulation-and-expression) · [Davul ve vurmalı çalgılar](#10-drums-and-percussion) · [Gitar tablatürü](#11-guitar-tab) · [Belge seçenekleri](#12-document-options) · [Yazılan ve gösterilen notasyon](#13-typed-and-displayed-forms) · [Kullanımdan kaldırılan yazımlar](#14-retired-spellings) · [Doğru bir betik yazma](#15-writing-a-correct-script)

<a id="1-document"></a>

## 1. Belge

Belge bir dizi satırdan oluşur. Etiketler açılı parantez içinde yazılmıştır: `<tempo=84>`, `<s>`, `<ly>`.

| Hat | Anlamı |
| --- | --- |
| `# Title` | Başlık. `## Subtitle`, `### Composer`, `#### Lyricist`, `##### Arranger` ve `###### Copyright` aynı şekilde çalışır: adı tek başına, her satıra bir düzey olacak şekilde yazın. Her seviyenin ilk satırı önemlidir. |
| `<tempo=84> <4/4> <1=C>` | Ayarlar: çeyrek nota temposu, zaman işareti ve tonalite. |
| `<m1>` | 1 ölçüsünü ve yeni bir müzik nota sistemini başlatır. `<m2>`, `<m3>` … sonraki ölçümlere başlayın. |
| `<s> 1 2 3 5 \|` | Bir müzik dizisi: bir müzik personeli etiketi, ardından notlar. |
| başka herhangi bir kelime satırı | Düz metin. Hiçbir zaman oynanmaz ve skorda görünmez. |

Etiketsiz bir nota satırı, boş bir satırdan sonra bile, üzerinde yazılı müzik kadrosunun (eğer yoksa 1 müzik kadrosu) devamını sağlar. Her müzik satırına müzik personeli etiketiyle başlayın ve notları düzyazı paragraflarından uzak tutun.

### Ayarlar

- Tempo `<tempo=84>` : dakikada çeyrek notalar, 30–240. Tempo sözcükleri sayıdan önce veya tek başına durabilir: `<tempo=Allegro 120>`, ♩ = 120 ile kalın *Allegro* yazdırır ve `<tempo=Andante mosso>` sözcükleri yazdırır ve tempoyu zaten çalışır durumda tutar (parçayı açtığında 60). Kelimeler bir harfle başlar; son sayı her zaman tempodur, bu nedenle "Tempo 1" değil "Tempo I" yazın.
- zaman işareti `<3/4>`, `<6/8>`: pay 1–16, payda 2, 4, 8 veya 16.
- tonu `<1=C>`, `<1=F#>`, `<1=Bb>` ; `m`'te minör tonalite sonu: `<1=Am>`, `<1=C#m>`.

Bir ölçü etiketinden sonra yerleştirilen ayar, tüm müzik notaları için o ölçünün ardından değişir: `<m5><tempo=90><3/4><1=G>`. Boş bir satırdan ve hemen altında bir müzik kadrosu satırından sonra, böyle bir satır, tıpkı çıplak bir `<m5>` satırı gibi, aynı ölçüde geçişi başlatır: `<s.2>` gibi ilk olarak orada yazılan bir ses veya şarkı sözü satırı, 5 ölçüsünde başlar. Bir geçişin satırları arasında yalnızca ayarı değiştirir.

### Eksik ölçü

`<m0>` gerçek uzunluğuyla bir anacrusis ölçüsüdür. `<m1>` onu takip ediyor.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

<a id="2-pitch"></a>

## 2. Ses perdesi

### Tonalitenin dizi dereceleri

`1` – `7`, müzikal tonalitenin tonik notası üzerindeki majör gamın gam dereceleridir, `0` ise dinlenmedir. C'te `1`, C4'tir (orta C).

| Yaz | Anlamı |
| --- | --- |
| `1 2 3 4 5 6 7` | C'te: C D E F G A B |
| `19` / `18` | Bir oktav yukarı/aşağı. `199` iki oktav yukarıdadır. Karşıt işaretler iptal edilir: `198` = `1`. |
| `4#` / `7b` | Yarım ton yukarı/aşağı. `##` ve `bb`'e izin verilir. |
| `0` | Dinlenme |

Aynı sayı, nerede görünürse görünsün aynı müzik perdesi anlamına gelir: bir melodide, bir akorun üst notası veya bası olarak.

Minör tonalitede sayılar aynı toniğe sahip majör dizinin derecelerini gösterir. Doğal minör dizi `1 2 3b 4 5 6b 7b` olarak yazılır. A minörde `3`, C♯; `3b` ise C’dir. Hiçbir derece kendiliğinden pesleşmez.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Harfler: not adları

Düzenleyici aynı müziği sayılar yerine nota adlarıyla gösterebilir ve düzenleyebilir ( cde görünümü). Harfler `c d e f g a h`'tir; `h`, B'tir ve `hb`, B♭'tir; Almanya'da ve Avrupa'nın büyük bölümünde olduğu gibi. Çıplak harfler müzikal tonalite imzasını takip eder: A majörde `a h c d e f g`, A B C♯ D E F♯ G♯'tir. Doğal bir keskinlik için `♮`'i, mutlak bir keskinlik veya düzlük için `#` ve `b`'i yazın. Oktav işaretleri `9` / `8` ve her ritim işareti sayılarla aynı şekilde çalışır.

Sayılar bir TonalScript dosyasının saklanan biçimidir; editör iki görünüm arasında çeviri yapar ve geçiş yapmak müziği asla değiştirmez. Ekranda hangisini daha kolay okuyorsanız onu seçin, ancak dosyaları yazın ve AI yanıtlarını sayılarla yazın: harflerle yazılmış düz bir metin dosyası çalınmaz (çıplak bir `d`, d akoru olarak bile okunur). `{-dcaba}` gibi TAB harf perdeleri istisnadır ve bir dosyada aynısını okur.

<a id="3-rhythm"></a>

## 3. Ritim

Süre işareti taşımayan nota dörtlüktür. Süre işaretlerini perdeden sonra yazın.

| Yaz | Anlamı |
| --- | --- |
| `1` | Çeyrek nota |
| `1_` `1__` `1___` | Sekizinci, on altıncı, 32. Her `_` değeri yarıya indirir. |
| `1'` | Noktalı: `1'` noktalı çeyrektir, `1_'` noktalı sekizincidir. |
| `1-` `1--` `1---` | Her `-` bir çeyrek ekler: yarım, noktalı yarım, tam. |
| `1_ 1_~` | Uzatma bağı: `~` işaretini aynı perdedeki ikinci notaya koyun. |
| `(1_2_3_)` | Triplet: İkinin zamanında üç eşit nota. |
| `0` `0_` `0-` | Geri kalanlar da aynı puanı alıyor. |
| `\|` | çizgileri ölçün. `\|\|` çift ölçüdür. |

Birlikte yazılan kısa notlar aynı ışını paylaşıyor: `1_2_3_4_`. Bir alan yeni bir ışın grubunu başlatır: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Akorlar ve armoni

### Birlikte notlar

Parantez içindeki notlar birlikte okunur, yukarıdan aşağıya veya herhangi bir sırayla yazılır: `[531]`, C'teki G E C'tir. Braket ondan sonra ritim işaretlerini alır: `[531]-` yarım notadır.

### Müzikal kadrodaki akor sembolleri

`[`'ten sonra gelen büyük harf, sesli bir akor sembolüdür: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Uluslararası kökleri kullanın (B, B doğaldır, Bb, B♭'tir). Parantez içindeki küçük harfler yalnızca editörün cde görünümündeki gerçek notlardır; bir dosyaya bunları sayı olarak yazın (`[531]`). Altıncı eklenmiş A majör akor, `[C6]` değil, `[Am7/C]` olarak aynı bas üzerinde minör yedincisi olarak yazılır. `CM7`, `C^7`, `Cmin7`, `Cø7` ve `C°7` gibi yaygın yazımlar kabul edilir.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Harmonik fonksiyonlar

Bir işlev, bir akoru tonalitedeki rolüne göre adlandırır. Büyük harf majör, küçük harf ise minördür.

| Yaz | C majörde |
| --- | --- |
| `T` `S` `D` | Tonik C, alt baskın F, baskın G (majör) |
| `t` `s` `d` | C minör, F minör, G minör |
| `DD` / `SS` | Baskın olanın baskın ( D majör) / alt baskın olanın alt dominantı ( B♭ majör) |
| `Tp` `Sp` `Dp` | Göreceli minör akorlar: A minör, D minör, E minör |
| `TP` | A majör |
| `Tg` `Dg` | Karşıt-göreceli akorlar: E minör, B minör |
| `N` / `n` | Yarım ton yukarı: D♭ majör / D♭ minör |
| `Dv` | Azaltılmış: B D F |
| `Dvv` | Azalan yedinci: B D F A♭. `DV` aynı akordur. |

İlkinden sonraki her harf akoru nasıl hareket ettirir:

| Mektup | Majör bir akordan | Minör bir akordan |
| --- | --- | --- |
| `p` / `P` | Kökü küçük üçlü aşağıya taşır | Kökü küçük üçlü yukarıya taşır |
| `g` / `G` | Kökü büyük üçlü yukarıya taşır | Kökü büyük üçlü aşağıya taşır |
| `N` / `n` | Kökü yarım ses yükseltir | Kökü yarım ses yükseltir |
| `v` | Kökü büyük üçlü yükseltir ve eksilmiş akor oluşturur | Kök aynı kalır ve eksilmiş akor oluşur |
| `v`'ten sonra `v` | azalan yedinciyi ekler |  |

Büyük harf ilişkisi majör akoru, küçük harf ise minör akoru verir. Kurallar:

- Bir yolda `v` hariç en fazla üç harf bulunur.
- Yalnızca `DD` ve `SS` bir harfi tekrarlar. Başka bir `T`, `S` veya `D` yeni bir akor başlatır: `TSD` üç akordur, `T S D`.
- İlişki harfleri tekrarlanmaz: `Tpp` bir akor değildir.
- Ritim yoldan sonra gelir: `T_` sekizinci notadan oluşan bir akordur, `T_S_D_` ise üç sekizinci notadan oluşan akordur.

Renk ve yedili , yoldan sonra yazılmıştır:

| Yaz | C'te Akor |
| --- | --- |
| `T'` / `T"` | Yedinci akor C E G B♭ ( C7 ) / majör yedinci C E G B ( Cmaj7 ) |
| `T~` | Askıya alınan dördüncü C F G |
| `T9` | Askıya alınan ikinci C D G |
| `T99` | Artırılmış C E G♯ |
| `T8` / `T88` | 2'i bırakın / 3 seslendirmesini bırakın |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Soprano–Fonksiyon–Bas ( SFB )

İşlevden önceki sayı üst notası 'tir; akor onun altında inşa edilmiştir. İşlevden sonraki sayı bas 'tir. Sondaki şekil bası yazmak yerine ters çevirmeyi seçiyor.

| Yaz | Sonuç C |
| --- | --- |
| `5T` | C majör G üstte: G E C |
| `19T` | C5 üstte: C5 G4 E4 |
| `5T1.` | Üstte G, basta C4 yazılı |
| `19T18.` | C5 G4 E4, C3'e göre |
| `T.` `T,` `T:` `T;` | Kökteki bas, üçüncü, beşinci, yedinci |
| `T/` `T\` | İkinci, dördüncü bas |

Bir figür bas sesini akorun altındaki en yakın diziye yerleştirir. Bir akorda en fazla dört ses notası bulunur.

Düz bir üçlünün dışında bir üst nota bunu tamamlıyor: `4T` askıya alınmış bir dördüncüdür (C F G), `7T` majör yedinciyi ekler, `6T`, 6'te akoru çalar (A minör, `6Tp` olarak yazılır) ve `2T` ek dokuzuncu olarak üçüncüyü korur ( C E G D). Açık puanlı galibiyet: `2T9` cezalı ikinci.

Armoni ilk üst nota kadar sürer, aksi takdirde ilk bas notası, aksi takdirde işlevin kendi ritmi (varsayılan olarak çeyrek).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Dizekler ve katmanlar

| Etiket | müzik personeli |
| --- | --- |
| `<1>` `<2>` `<3>` | Genel müzik notaları, numara sırasına göre tiz nota anahtarı |
| `<s>` `<a>` `<t>` `<b>` | Soprano, alto, tenor (tiz 8vb), bas |
| `<p>`, ardından `<rh>` ve `<lh>` | Sağ ve sol el ile piyano kuyruklu müzik kadrosu |
| `<g>` | TAB'li gitar müzikal kadrosu |
| `<d>` / `<r>` | Bateri kiti / tek hatlı perküsyon |

Harften sonraki bir sayı, bu türden başka bir müzik kadrosunun adını verir (`<s2>`, `<rh2>`). Bir nokta aynı müzik kadrosuna bağımsız bir katman (ses) ekler: `<s.2>`, `<rh.2>`. Enstrüman etiketleri kendi satırlarında sesi seçer: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` ve diğerleri.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Sürekli katmanlar

Bir katman bas sesini başka bir katmandan alabilir: katman etiketine `bass=` ve katmanın adını yazın. Üst nota, bas veya şekil olmadan yazılan her işlev, başladığında o bas katmanında ses çıkaran notanın üzerinde durur ve bu bas notası ters çevirmeyi seçer (kök, üçüncü, beşinci veya yedinci; diğer herhangi bir not kök konumunu korur). Katman, F3'ten yukarı doğru yakın konumda üç üst sesi çalar; bas katmanı tek başına basları çalar.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Burada ikinci `T`, E3'in üzerine oturur ve `T,` olur. Yedincinin üzerindeki bir `D` (G altında F) V⁴₂ okur. Yazılı sayı veya şekil içeren işlevler bunları tam olarak korur. `bass=`'i bir kez yazın; sonraki satırlar düz `<rh.2>`'i kullanabilir. Akıllı seslendirme (`<voicing=full>`) yine de o bas yerine seslendirmeler arasından seçim yapar. Akıllı seslendirme ve `<doubling=omit>` ile üst sesler bas notasının müzikal perde sınıfını tekrarlamaz, dolayısıyla asla basla birlikte oktavlar halinde hareket etmezler: bir üçlü diğer iki tonunu (kök bas üzerinde, üçüncü ve beşinci) korur. `<fifth=omit>` daha sonra yedinci akorda (üçüncü ve yedinci) olduğu gibi yalnızca iki üst tonun kaldığı yerde beşinciyi düşürür.

Akor etiketleri her yerde aynı kuralı uygular: Başka bir müzik ekibinin bası yazılı bir akorun yedincisi olduğunda, analiz yedinci akoru okur. Bu aynı zamanda Akıllı seslendirme akorun beşincisini dışarıda bıraktığında da geçerlidir.

### Üst katmanlar ve piyano el eşleştirmesi

Üst katman, sürekli katmanın aynasıdır: `top=` ve katmanın adını yazın. Kendi üst notası olmadan yazılan her fonksiyon, başladığında o katmanda ses çıkaran notanın altında durur. Adlandırılmış katman o üst notayı çalar; üst katman, altında bir elin ulaşabileceği bir akoru çalar: bas aralığındaki bas (yaklaşık E2 – D3) ve basın üstüne yakın iki iç nota, tümü üst notanın altındadır. Şekli olmayan bir fonksiyon kök konumdadır; rakamlar ve yazılı bas numaraları hala bası seçmektedir. Akor tonu olmayan bir üst nota (geçen nota) yalnızca ses kaydını ayarlar. Adlandırılmış katmanın bulunduğu yerde akor alçakta kalır ve her akor tonunu kendisi çalar. Bir katman `bass=` veya `top=`'i alır.

Bir piyano kuyruklu müzik kadrosunda (`<p>`) iki el, bir nitelik olmaksızın çiftleşir. `<lh>`'teki çıplak işlev, tam olarak `top=`'te olduğu gibi sağ el notasının altında durur ve `<rh>`'teki çıplak işlev, tam olarak `bass=`'te olduğu gibi sol el notasının üzerinde durur. Katmanlar numaraya göre eşleşir (`<rh.2>` ile `<lh.2>`). Her iki elin de işlevleri yazdığı yerde hiçbir şey eşleşmez. Yazılı üst notalar, yazılı baslar ve braket akorları tam olarak yazıldığı gibi kalır. Hiçbir zaman otomatik olarak eşleşmeyen başka bir katman veya org, klavsen ve koro parçaları için `top=` veya `bass=` yazın.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Burada sol el oynuyor G2 D3 G3 altında B4, C3 E3 G3 altında A4, D3 F♯3 A3 altında G4ve G2 D3 B3 altında F♯4, bu geçici bir nottur: akor sade bir tonik olarak kalır.

Her müzik ekibi kendi zaman çizelgesini tutar. Ölçü etiketleri müzikal porteleri yukarı doğru sıralar: her müzik portesinin ikinci ölçüsünden önce `<m2>` yazın veya bu sistemin müzik portelerinin önüne bağımsız bir `<m2>` satırı koyun.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Şarkı sözleri, akor sembolleri ve nota metni

Veri satırları ait oldukları müzik kadrosunu takip eder. `:`'ten sonraki hedef, müzik kadrosunu açıkça adlandırır.

| Satır | Anlamı |
| --- | --- |
| `<ly> …` | Şarkı sözleri, nota başına bir hece. `<ly:s>` sopranoyu hedef alır, `<ly2:s>` ise 2 dizesidir. `<ly^:s>`, müzik asasının üzerindeki satırı yazdırır. |
| `<ch> …` | Müzikal asanın üzerinde gösterilen akor sembolleri. Sessiz. |
| `<fn> …` | Alt müzik çubuğunun altında Romen rakamlarıyla gösterilen işlevler. Sessiz. |
| `<tx> … </tx>` | Skorla ilgili metin, tek satırda. |
| `<pd> …` | Pedalı uzatın (piyano) veya çalmasına izin verin (gitar), nota başına bir işaret. Sessiz veriler. |
| `<tb:g1> …` | `g1` müzik personeli için Gitar TAB (bölüm 11). |

Şarkı Sözleri. Heceleri boşluklarla ayırın ve müziğin ölçü çizgilerini koruyun. Sondaki kısa çizgi bir kelimeyi birleştirir ( `Morn- ing` ), `_` önceki heceyi sonraki notanın üzerine uzatır ve `*` bir notayı atlar. Ayetten sonraki bir `^` ( `<ly^:s>`, `<ly2^:s.2>` ), koro ile müzik kadrosunu paylaşan bir solo için olduğu gibi, müzik kadrosunun üzerindeki bu satırı yazdırır.

Akor çizelgeleri. Yalnızca akor ölçüsünde akorlar ölçüyü eşit olarak böler: 4/4'te `[C] [G]`, G'i 3 ritmine yerleştirir. Ölçüde bir tutma, dinlenme veya ritim işaretiyle akorlar nota ritmini kullanır: işaretlenmemiş bir akor çeyrektir, her `-` onu çeyreklik daha uzun tutar ve `0` çeyrek dinlenmedir, dolayısıyla `[C] - - [G]`, G'i 4 ritmine yerleştirir. `·`, ritminde bir akoru gizler. `<ch>` satırı yalnızca bir etikettir; Akorları duymak için onları bir müzik kadrosuna yazın.

Bir grafikteki işlevler. `<fn> T | D' T |`, C'te I, V⁷, I etiketlerini kullanır. Bir `<fn>` satırında `D` baskın anlamına gelir; `<ch>` sırasındaki `D`, D majör akorudur. Bir `<fn>` sırası akor sırası ile aynı ritmi korur: `<fn> T - - D |`, I'i vuruş 1'e ve V'yi vuruş 4'e koyar ve `T_` veya `D__`, bir müzik kadrosundaki gibi bir işlevi kısaltır. `<fn>` satırındaki parantezler gerçek akor sembolleridir; işlevleri çıplak olarak yazın.

Puan metni. `<tx> rit. </tx>` kendi çizgisinde yukarıdaki müzik çizgisinin ilk ölçüsüne gidiyor; `<tx> <m5> a tempo </tx>` ölçüyü adlandırır. Bir müzik satırının içinde o ritmi işaretler. "Tutti", "Solo", "S solo" veya "Chor" gibi topluluk girişleri kalın harflerle yazdırılır ve "cresc.", "dim.", "rit.", "poco a poco cresc." gibi performans talimatları bulunur. veya italik olarak "(cresc.)".

Pedalı. Bir `<pd>` satırı, nota başına bir saldırı işareti tutar: `P` o notada sürdürme pedalına basar (aşağıdayken tekrar yazılır, pedalı değiştirir), `*` bu notadan sonra onu bırakır ve `-` onu olduğu gibi bırakır. `|` ölçüleri ayırabilir. Piyanoda her iki el de pedalı paylaşır ve Ped olarak yazdırılır. parantez; Bir gitarın müzik kadrosunda aynı sıra notaların çalmasını sağlar. Bunu oynatma, MIDI dışa aktarma ve MIDI çıkışı takip eder (CC64). Notaları asla değiştirmez. Org, klavsen ve uzatma pedalı olmayan diğer klavyelerde sıra korunur ancak gizli ve sessizdir.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

Çok satırlı satırlar. Kendi etiketi ve eğik çizgiyle kapatılmış bir şarkı sözü, akor veya pedal satırı birkaç satıra sarılabilir ve tek satır olarak okunabilir: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. müzikal personel etiketleri asla kapanmaz. Bir TAB satırı kapanış etiketi olmadan sarılır: hemen altında TAB şekliyle başlayan etiketsiz bir çizgi aynı satırı devam ettirir (11 bölümü).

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

| Yaz | Anlamı |
| --- | --- |
| `\|: … :\|` | Bir kez tekrarlayın (iki geçiş) |
| `:\|*3` | Toplamda üç geçiş (2–16) |
| `\|>` … `:\|` | İlk bitiş. İkinci son yineleme işaretini takip eder; `>\|` daha uzun bir ikinci bitişi, `>\|\|` ise kapalı bir braketle kapatır. |
| `%` | Önceki ölçüyü kendi ölçüsünde tek başına tekrarlayın |
| `\|\|` | Çift ölçü |
| `<m8><d.c. al fine>` | Bir ölçüde atlar: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | 1 ölçüsünden A bölümü. `@[>ABBA]` oynatma sırasını ayarlar. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

İkinci bitişin ilk notasındaki nota bağı (`~`), ilk bitişin son notasını değil, ilk bitişten önce yazılan notayı sürdürür. Burada her iki son da ikinci ölçünün C'ini tutar:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Oktav işaretleri

`<+8>` o müzik kadrosunun aşağıdaki müziğini bir oktav daha yüksekte çalar ve 8va çeker; `<-8>` 8vb ile bir oktav daha düşük. `<+0>` normal kayda geri döner. İşaretler birbirinin yerine geçer ve asla istiflenmez; kapanış etiketleri yoktur.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Artikülasyon ve ifade

Bir ifade bulamacı, iki veya daha fazla notayı tek yıldızlarla çevreler. Her diğer işaret, işaretlediği notanın, akorun veya işlevin hemen önüne yazılan bir ayraç önekidir. Önek yığını: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Yaz | Anlamı |
| --- | --- |
| `*1_2_ 3*` | ifade bulamaç |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, vurgu, marcato, fermata |
| `{ppp}` … `{fff}` | Dinamikler: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Editoryal dinamik: düz olan gibi oynatılır ve parantez içinde yazdırılır |
| `3 {br}4` | 3'ten sonra nefes işareti: nefesi takip eden notanın önüne yazın |
| `3 {cs}4` | 3'ten sonraki caesura, aynı şekilde yazılmıştır |
| `{ap}[531]` | Arpejli akor |
| `{2}1` `{32}1` | Nottan önce Grace notları |
| `{tr}3` | Ölçeğin üst komşusuyla tril yapın; `{tr#}` / `{trb}` onu değiştir |
| `{mo}` / `{mo/}` | Üst / alt mordent |
| `{tm}` `{tm/}` `{tm//}` | Tremolo 32., 8. ve 16. sıralarda |
| `{tn}5` / `{tn/}5` | Dönüş / ters dönüş; `{tn#}` / `{tnb}` üst komşuyu değiştirir |
| `{cr}1` … `{/cr}4` | Kreşendo saç tokası; `{/cr}` durduğu notadan önce onu kapatır |
| `{dim}1` … `{/dim}4` | Diminuendo firkete, aynı şekilde kapalı |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Bir notta vurgu dinamikleri; `{fp}` piyanoya devam ediyor |
| `{fe}0` `{f}0` | Bir fermata veya dinlenme halindeki bir dinamik |
| `{ca}4` / `{(ca)}4` | Nezaket tesadüfi, sade veya parantez içinde; ses değişmiyor |
| `{f0}` … `{f5}` | Parmak numarası ( 0 = açık dize); bir akorda nota başına alttan bir basamak: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Daire içine alınmış dize numarası; `{f2}{s3}5` her ikisini de birleştirir |
| `·` `·_` `·'` | Görünmez dinlenme: katmanın zamanını tutar ve hiçbir şey yazdırmaz |

Vurgular daha yüksek sesle çalınır ve staccato notalar yarı uzunlukta çalınır. Bir saç tokası aynı zamanda parçasının bir sonraki dinamiğinden veya saç tokasından önce de biter. Kendi sesiyle dinamik bir ses; kendine ait dinamiği olmayan bir ses, müzik kadrosundaki diğer seslerin izlerini takip eder. `<groove=swing>` veya `<groove=inegal>` notasyonu değil performansı değiştirir. Swing, noktalı bir notadan, bir nota beraberliğinden veya bir dinlenmeden sonra da dahil olmak üzere, vuruş dışı sekizinci sırada başlayan her notayı geciktirir.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

Aralıkları. Son notadan sonraki daha yakın, `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` veya `{fe}`'i, daha yakına kadar her notanın üzerinde bir aralığa dönüştürür: `{st}1 2 3 4{/st}`. Kendi yakını olmayan bir önek hala bir notayı işaret eder. Aralıklar ölçüleri aşabilir ve yığınlanabilir: `{st}{ac}1 2{/ac} 3{/st}`. Bir dinamik diğerine kadar sürdüğü için dinamiğin aralık biçimi yoktur.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

İşaret notaları çalınır ancak söylenmez, örneğin bir vokal müzik kadrosunda yazılan bir giriş gibi. `{cu}` … `{/cu}` bunları normal boyutta ve `{cu-}` … `{/cu-}` küçük boyutta yazdırır. Piyanoda çalıyorlar, Chimera onları asla söylemiyor ve şarkı sözü satırları onları atlıyor, dolayısıyla şarkı sözlerinin onlar için `*`'e ihtiyacı yok. İşaret notalarının söylenen notalarla örtüştüğü yerde, bunları başka bir katmana (`<s.2>`) yazın.

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` ve `{cs}`, müzik kadrosunun bir önceki notasına aittir ve onlardan sonra bir notaya ihtiyaç duyar; zamanlamayı değiştirmezler. Müzik kadrosunun üzerinde tempo sözcükleri, editoryal bir dinamik, bir nefes, bir duraklama ve şarkı sözlerinden oluşan bir koro pasajı:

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

## 10. Davul ve vurmalı çalgılar

`<d>` bir bateri kitidir, `<r>` ise tek satırlık bir perküsyon müzik kadrosudur. Her enstrüman bir harftir; sayılar 1–9 aynı harfleri yazın.

| tonalite | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mektup | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Ses | tekme | tuzak | kapalı hi-hat | düşük tom | tom'un ortası | yüksek tom | kaza | binmek | hi-hat'ı aç |

Büyük harf bir vurgu ekler ( `S` ). `[kx]` birlikte vurur, `(k_s_x_)` üçlüdür, `{s}s` zarafet vuruşudur, `{tm}s` yuvarlanır ve `0` dinlenmedir. `·`, dinlenmeden ritmi sessiz tutar. `<r>`'te `t` bir teftir. `<ly:d>`, `R L R L` gibi yapıştırma yazıyor. Diğer vuruşlar: `sb` hayalet trampet, `s#` çapraz çubuk, `k̶` akustik bas davul, `x̶` pedal hi-hat ve `r̸` ride bell.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
```

<a id="11-guitar-tab"></a>

## 11. Gitar tablatürü

Bir TAB sırası tam telleri ve perdeleri tutar. Parantez içindeki bir şekil, dizeleri en düşükten (6 dizisi) en yükseğe (1 dizisi) kadar listeler; `-` bir diziyi sessiz bırakır, `x` sessiz bir saldırıdır. 0–11 perdeleri `0123456789AB`'tir; yukarıdaki bir nokta 12'i ekler. Süre parantezleri takip eder.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` ve `<capo=2>`, cihazı TAB'ten önce ayarlar. cde görünümünde aynı perdeler harflerle ( `{-dcaba}` ) yazılmıştır. Lavtalar ve eşleştirilmiş kurslar da dahil olmak üzere TAB dilbilgisinin tamamı editörün TAB referansında bulunmaktadır.

Bir TAB satırı sarılabilir: hemen altında bir şekille başlayan bir çizgi, yeni bir etiket olmadan satırı devam ettirir. Bir satırın başlangıcındaki `{ff}` veya `{2}` gibi kısa bir ayraç bir şekil değil, bir ifade veya zarafet önekidir.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Yukarıdaki iki nokta 24'i ekler. Bir şeklin önündeki sayı, bu dizelere işaret eden bir iğnedir: `<tb:g1> 1{----1-} 3{----5-} |`.

Bir gitar müzik kadrosunda, parmak ve tel numaraları (bölüm 9) otomatik TAB'i yönlendirir: `{f0}` açık bir tel ister, perdeli bir nota için `{f1}` – `{f4}` ve N teli için `{sN}`. Yazılı TAB konumları taşınmaz.

<a id="12-document-options"></a>

## 12. Belge seçenekleri

| Etiket | Etki |
| --- | --- |
| `<voicing=full>` | Akıllı seslendirme: işlevler, bir cümle boyunca ilerleyen yumuşak sesi seçer. Yazılı üst ve bas notaları sabit kalır. |
| `<voicing=off>` | Varsayılan: her işlev, üst notasının altında yakın seslendirmesini kullanır. |
| `<fifth=omit>` / `<fifth=keep>` | Akıllı seslendirme mükemmel beşinciyi düşürebilir / koruyabilir |
| `<doubling=omit>` / `<doubling=allow>` | İç seslerde/çiftlerde tekrarlanan müzik perdesi derslerine izin verilmez |
| `<third=omit>` | Güç akor seslendirme |
| `<temperament=just>` | Oynatma ayarı: `equal` (varsayılan), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | Hz cinsinden A4, 380–480 (varsayılan 440) |

Bu ton etiketleri olmadan, Tam seslendirme akorların tamamını korur. Bunlardan birini yazdıktan sonra hem `fifth` hem de `doubling` yazın ki sonuç açık olsun.

<a id="13-typed-and-displayed-forms"></a>

## 13. Yazılan ve gösterilen notasyon

Editör bazı işaretleri birleştirici semboller olarak gösterir. Her iki yazım da aynı anlama gelir ve dosyalar her ikisini de kullanabilir.

| Yazıldı | Görüntülendi |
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

Bir tesadüfi, yazıldığı sıra ne olursa olsun, tesadüfi konumda birleştirilmiş bir vuruş olarak saklanır: `4#9`, `49#` ve `4̇#`'in tümü `4̸̇` olur; `3b9`, `3̶̇` olur. Kaydedilmiş bir dosyada diyezleri veya bemolleri aramak için konturu arayın (U+ 0338 diyez, U+ 0336 bemol). `ḃ` veya `ḅ` gibi birleşik Unicode biçiminde yapıştırılan metin, birleştirici oktav noktasıyla `b` olarak okunur.

<a id="14-retired-spellings"></a>

## 14. Kullanımdan kaldırılan yazımlar

Bu eski biçimler gramer değildir; onları yazmayın. Editör, eski bir dosya açıldığında bunları bir kez dönüştürür.

| Eski | Mevcut |
| --- | --- |
| `<title="…">`, `<composer="…">` | `# Title`, `### Composer` |
| `<tab> … </tab>` | `<tb:g1> …` |
| `<C:s1>`, `<L>`, `<s1-ly>` | `<ch:s1>`, `<ly>`, `<ly:s1>` |
| `</+8>`, `</-8>` | `<+0>` |
| `**…**`, `***…***` | `{ac}`, `{st}` her notanın önünde (eski yıldız dizileri bir bildirimle kaldırılır) |
| `:\|x3`, `:\|×3` | `:\|*3` (eski biçim hala oynatılıyor ancak yeniden yazılmıyor) |
| `#` yorum satırları | düz metin satırları |

<a id="15-writing-a-correct-script"></a>

## 15. Doğru bir betik yazma

Bu bölüm, insanların ve AI asistanlarının en sık yaptığı hataları, her birini önleyen kuralla toplar.

### Bir sayı hangi oktavdadır

`1` – `7` düz sayıları bir oktavda yer alır: müzikal tonalitenin tonik notasında C ( C4 ) veya üstünde başlar ve C5'in altında kalır. `8` ve `9`, bir sayıdan sonra onu bir oktav aşağı veya yukarı hareket ettirir; asla derece dereceleri değildirler.

| tonalite | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| A küçük ( `<1=Am>` ) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Hiçbir müzik ekibi sizin için kaydı değiştirmez: `<b>` veya `<lh>` üzerindeki `1`, `<s>` üzerindeki `1` ile aynı müzik perdesidir. Basları ve sol eli `8` veya `88` ile yazın. Tipik aralıklar, tonalite olarak - C sayıları: soprano `1` – `59` ( C4 – G5), alto `58` – `29` ( G3 – D5), tenor `18` – `5` ( C3 – G4), bas `388` – `1` (E2 – C4); `188` – `1` ( C2 – C4 ) hakkında piyano sol el. Bir müzik portesinde (`[C]`, `[Am]`) yazılan akor sembolleri, her müzik portesinde orta C civarında ses çıkarır, bu nedenle bunun yerine sol el veya bas rakamlarla yazılır.

### Bir ölçü sayma

Her ölçüyü çeyrek notalarda sayın. Zaman işaretine eşit olmalıdır: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Yalnızca anacrusis `<m0>` daha kısadır.

| 4/4 cinsinden ölçün | Sayım |  |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | doğru |
| `3- 2 1-` | 2 + 1 + 2 = 5 | biri çok fazla yendi |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | doğru |

6/8'te vuruş noktalı bir çeyrektir: `1' 2'`, `1_2_3_ 4_5_6_` ve `1--` tam ölçülerdir.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Uygun şarkı sözleri

Her ölçüde, heceler artı `_` ve `*` o ölçünün notalarına eşit olmalıdır; dinlenmeler ve bir nota bağının ikinci notası hece almaz. Müziğin ölçü çizgilerini şarkı sözü satırında tutun. Korece, Japonca ve Çince, nota başına boşluklarla ayrılmış bir karakter alır.

### Bitişler

`|>`, `:|` ile kapanan ilk sonun yalnızca başlangıcını işaret eder. İkinci son, bu tekrar işaretinden hemen sonra başlar ve açılış işareti yoktur: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Yalnızca bir ölçüden daha uzun olan ikinci bir sonun sonunda `>|` (veya `>||`) gerekir. İkinci sona bağlanan bir nota (ilk notasında `~`), `|>`'ten önceki notayı devam ettirir.

### Gitar

Bir TAB sırası gitarın tüm parçasıdır: notasyonu ve TAB'i yazdırır ve ses çıkarır. Aynı akorları `<g>` müzik kadrosu satırına tekrar yazmayın, aksi takdirde gitar bunları iki kez çalar. Bir biçimde, `-` çalınmayan bir yaylıdır ve `x` sessiz, vurmalı bir vuruştur: açık bir D akoru `{xx0232}` değil `{--0232}`'tir.

### Kısa bir kontrol listesi

1. Tempoyu, zaman işaretini ve tonaliteyi içeren bir ayar satırı; `m`'te küçük tonalite sonu.
2. Her müzik serisi kendi müzik personeli etiketiyle başlar; `<p>`, `<guitar>` ve `<drum>` kendi hatlarında tek başına duruyor.
3. Her müzik kadrosunun her ölçüsü zaman işaretine eklenir ve bir sistemin tüm müzik notaları aynı sayıda ölçüye sahiptir.
4. Bas ve sol el `8` veya `88`'i kullanır; sesler sırasını ve aralığını korur.
5. Minör tonalitede doğal minör için `3b`, `6b` ve `7b`; `7` yalnızca ana ton için.
6. Şarkı sözleri notalara ölçü ölçü uyuyor.
7. 14 bölümünden hiçbir şey yok.

---

TonalScript dilbilgisi © 2026, TonalScript projesi. Bu belge [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) kapsamında lisanslanmıştır. Ticari olarak da atıfta bulunarak paylaşabilir ve uyarlayabilirsiniz. "TonalScript" ve "TonalPad" adları onun tarafından lisanslanmamıştır.
