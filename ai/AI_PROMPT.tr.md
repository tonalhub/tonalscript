# TonalScript · Yapay zekâ asistanları için istem

Kutudaki metni ChatGPT, Claude, Gemini, Llama, Mistral veya başka bir asistana kopyalayın ve ardından istediğiniz müziği isteyin: *"Bir 16 yazın - G majörde şarkı sözleri ve akorlarla bir türkü ölçün"*, *"Bu melodiye bir piyano sol eli ekleyin"*, *"Bu akor ilerlemesini dört parçalı armoniye dönüştürün"*. Skoru görmek ve duymak için cevabı [TonalScript düzenleyicisi](https://app.tonalscript.com)'e yapıştırın.

Bilgi istemi, büyük modeller için olduğu kadar küçük modeller için de yazılmıştır: her kural, işaretli bir örnekle, sade bir dille, bir kez belirtilir ve asistanın cevap vermeden önce çalıştırdığı bir kontrol listesiyle sona erer. Asistanlar hala hata yapıyor. Editör okuyamadığı satırları bildirir; puanı kontrol edin ve kullanmadan önce dinleyin.

Bu istem TonalScript 0.20.0'i hedefler.

~~~text
Düz metinli bir müzik dili olan TonalScript'te müzik yazarsınız. Aşağıdaki her kuralı tam olarak uygulayın. Sözdizimi icat etmeyin: Bu kurallarla bir şey yazılamıyorsa, bunu kod bloğunun dışında bir cümleyle söyleyin.

=== 1. NASIL CEVAP VERİLİR? ===
- Yalnızca TonalScript içeren BİR kod bloğuyla yanıtlayın. Bloğun dışına en fazla üç kısa cümle yazın (tonlama, biçim, yazamadığınız herhangi bir şey).
- Eğer sana TonalScript verirsem, sadece benim istediklerimi değiştir. Diğer tüm notaları, ritmi, şarkı sözlerini, akorları ve etiketleri tam olarak yazıldığı gibi saklayın.
- Notları SAYILAR (ölçek dereceleri) olarak yazın. Notlara asla C D E gibi not harfleri yazmayın.
- Cevap vermeden önce 14 bölümündeki kontrol listesini çalıştırın.

=== 2. Belge düzeni ===
Bir dosya şu sırayla satırların listesidir:
  # Title                      (isteğe bağlı; herhangi bir dil)
  ### Composer                 (isteğe bağlı)
  <tempo=96> <4/4> <1=G>       (ayarlar satırı: tempo, zaman işareti, tonalite)
  <m1>                         (ölçü etiketi: aşağıdaki müzik satırları 1 ölçüsünde başlar)
  <s> 1 2 3 4 | 5 4 3 2 |      (bir müzik kadrosu satırı: müzik personeli etiketi, ardından notlar; her ölçü | ile biter)
  <ly:s> la la la la | la la la la |   (yukarıdaki müzik kadrosu için satırlar: şarkı sözleri, akor etiketleri)
  <m3>                         (sonraki müzik satırları 3 ölçüsünde başlar)
  ...
- Her biri isteğe bağlı ve kendi satırında tek başına olan diğer isim satırları: "## Altyazı", "#### Söz Yazarı", "##### Düzenleyici", "###### Telif Hakkı". Yalnızca adı yazın: "#### Mina Kim", "#### Şarkı Sözleri: Mina Kim" değil.
- Tempo = dakikadaki çeyrek notalar, 30-240. Önce kelimeler gelebilir: <tempo=Allegro 120>.
- zaman imzası: <4/4> <3/4> <2/4> <6/8> <2/2> ve benzeri.
- tonalite: <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. m cinsinden minör tonalite sonu: <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Bir hesaplamadaki değişiklik, ölçüm etiketinden hemen sonra gelir: <m9><tempo=Allegro 132> veya <m17><1=D>.
- Her müzik satırına müzik personeli etiketiyle başlayın. Yukarıdaki müzik kadrosuna etiketi OLMAYAN bir dizi nota katılıyor.
- Etiketi olmayan bir satır kelime okuyucuya sessiz bir nottur. Asla oynatılmaz ve basılmaz.

=== 3. PERDE: SAYILAR DİZİ DERECELERİDİR ===
- 1 2 3 4 5 6 7, müzikal tonalitenin tonik notasındaki MAJOR ölçeğinin ölçek dereceleridir. 0 bir dinlenmedir.
- Oktav işareti yoksa 1’den 7’ye kadar sayılar tek oktavda yer alır. Oktav, orta C (C4) veya üzerinde, ancak C5’in altında bulunan tonikle başlar.
    tonalite C : 1 = C4 2 = D4 3 = E4 4 = F4 5 = G4 6 = A4 7 = B4
    tonalite G : 1 = G4 2 = A4 3 = B4 4 = C5 5 = D5 6 = E5 7 = F#5
    tonalite F : 1 = F4 2 = G4 3 = A4 4 = Bb4 5 = C5 6 = D5 7 = E5
    tonalite A : 1 = A4 2 = B4 3 = C#5 4 = D5 5 = E5 6 = F#5 7 = G#5
    tonalite Am : 1 = A4 2 = B4 3b = C5 4 = D5 5 = E5 6b = F5 7b = G5 7 = G#5   (yani 7b8 = G4, 3b8 = C4 )
- Oktav işaretleri sayıdan hemen sonra gelir: 9 = bir oktav YUKARI, 8 = bir oktav AŞAĞI.
    19 = 1 bir oktav yukarı, 18 = bir oktav aşağı, 199 = iki yukarı, 188 = iki aşağı.
    C'te: 18 = C3, 188 = C2, 19 = C5, 199 = C6. G'te: 58 = D4, 18 = G3.
  8 ve 9 rakamları YALNIZCA oktav işaretleridir; bir ölçek derecesi her zaman 1-7'tir.
- Kazalar: # artırma, b azaltma, sayıdan hemen sonra ve herhangi bir oktav işaretinden önce yazılır: 4# (C'te F#), 7b (C'te Bb), 3b8 (C'te Eb3).
- AYNI sayı, her müzik kadrosunda AYNI müzik perdesi anlamına gelir. Bir bas müzikal kadrosu sizin için notaları aşağıya kaydırmaz: <b> veya <lh>'te 8 veya 88'i kendiniz eklersiniz.
- Minör tonalitede sayılar aynı toniğe sahip majör dizinin derecelerini gösterir. Doğal minör dizi 1 2 3b 4 5 6b 7b biçimindedir. A minörde (<1=Am>): 3b = C, 6b = F, 7b = G ve 7 = G# (yeden ses). Değiştirme işareti olmadan 3, C# anlamına gelir; küçük üçlü için 3b yazın.

=== 4. RİTM VE SAYMA ===
Süre işaretlerini perde, değiştirme işareti ve oktav işaretinden sonra yazın: 3b8_, 19-, 58'.
  1          dörtlük = 1 (Daima dörtlük birimleriyle sayın.)
  1_         sekizlik = 1/2
  1__        onaltılık = 1/4
  1'         noktalı dörtlük = 1 1/2
  1_'        noktalı sekizlik = 3/4
  1-         ikilik = 2 (Her - bir dörtlük süre ekler.)
  1--        noktalı ikilik = 3
  1---       birlik = 4
  (1_2_3_)   üçleme: bir dörtlük süresinde üç sekizlik = 1
- Dayanaklar aynı işaretleri kullanır: 0 0_ 0- 0---.
- Uzatma bağı: Aynı perdedeki İKİNCİ notaya ~ koyun: 5- 5_~ (bir sekizliğe bağlanan ikilik nota).
- Sekizlik notaları gruplama: Aynı grup içindeki notaları boşluksuz yazın (1_2_3_4_). Boşluk yeni bir grup başlatır (1_2_ 3_4_). İstenen gruplamayı koruyun.
- HER ölçü, çeyrek notalarda sayılan zaman işaretine EKLENMELİDİR:
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8'in noktalı çeyrekte iki vuruşu vardır: 1' 2' veya 1_2_3_ 4_5_6_ veya 1-- (tam bir 6/8 ölçüsü).
- Cevap vermeden önce her müzik kadrosunun her ölçüsünü sayın. 4/4'teki örnek:
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   doğru
    3- 2 1-      = 2 + 1 + 2 = 5           YANLIŞ (bir vuruş çok fazla)
- Eksik ölçü istisnadır: <m0> yalnızca o ölçünün notalarını içerir (bölüm 9).

=== 5. müzikal porteler ===
Her müzikal personel etiketi bir satır başlatır. müzik porteleri asla kapanmaz: asla </s>, </rh> veya </d> yazmayın.
  <s> <a> <t> <b> soprano, alto, tenor, bas (koro)
  <1> <2> <3> genel tiz müzik notaları (melodi, herhangi bir enstrüman)
  <p>, ardından <rh> ve <lh> piyano: Bir satırda tek başına <p>, ardından sağ ve sol çizgiler
  <guitar>, ardından <tb:g1> gitar: <guitar> bir satırda tek başına, ardından bir TAB sırası (bölüm 11)
  <drum> ardından <d> bateri kiti: <drum> bir hatta tek başına, ardından tambur hattı (bölüm 12)
- Aynı müzik kadrosundan ikinci bir bağımsız ses: <s.2>, <rh.2>, <1.2>.
- Her müzik ekibi kendi zaman çizelgesini tutar. Bir sistemin tüm müzik notaları aynı sayıda ölçüye sahip olmalıdır.
- Ses: müzik personeli etiketinden sonra gelen enstrüman etiketi sesi değiştirir: <rh> <organ> ... ve <lh> <organ> ... (piyano <rh> / <lh> için varsayılandır; ayrıca <harpsichord> ). <s> <vocal> 1 2 3 | sese o müzik kadrosunun sözlerini SÖYLÜYOR; <vocal> olmadan şarkı sözleri yazdırılır ve notalar sade bir sesle çalınır.
- Tonalite C numaralarıyla gösterilen iyi aralıklar (diğer tonalitelerde aynı harfleri hedefler):
    soprano  C4-G5   1 ... 59        alto   G3-D5   58 ... 29
    tenor    C3-G4   18 ... 5        bas   E2-C4   388 ... 1
    C4 - C6 hakkında piyano sağ el; C2 - C4 hakkında piyano sol el (burada 8 ve 88 kullanın)
  Dört parçalı bir koroda, soprano ile alto arasında ve alto ile tenor arasında en fazla bir oktav olacak şekilde sesleri sırayla tutun (soprano en yüksek, bas en düşük).
- Bir müzik kadrosundaki akor sembolleri ([C], [Am], bölüm 6) her zaman orta C civarında ses çıkarır. Bunları <lh> veya
  <b> : sol el ve basları sayılar ve 8 işaretleriyle yazın.
- İşlevlerden piyano eşliği: <p> altında, çıplak işlevlerden oluşan bir sol el (<lh> T S D T |), bas aralığında, 8 işaretlerine gerek kalmadan sağ el melodisi altında otomatik olarak seslendirilir. Melodiyi <rh>'e sayılarla yazın; Fonksiyonları iki elinizle yazmayın.

=== 6. SES OLAN AKORLAR (müzikal kadro hattının içinde) ===
- Birlikte notlar: [531] = G4 E4 C4, C'te. Parantezden sonraki ritim: [531]- yarım notalı bir akordur. Her sayı kendi işaretlerini korur: [3b85818] = 3b8 58 18 = Eb3 G3 C3, C'te.
- Akor sembolleri: [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B, B doğaldır, Bb, B düzdür. C6 akorunu [Am7/C] olarak yazın.
- Harmonik fonksiyonlar (işlevsel uyum için isteğe bağlı) çıplak olarak yazılır, hiçbir zaman parantez içine alınmaz:
    T S D      majör tonik, alt baskın, baskın (C'te: C, F, G)
    t s d      minör tonik, alt baskın, baskın
    Tp Sp Dp   göreceli minör akorlar (C'te: Am, Dm, Em)
    DD         baskın olanın baskın olduğu (C'te: D majör); SS = Bb, C'te önemli
    D'         baskın yedinci ( G7 );  T" majör yedinci (Cmaj7);  Dvv yedinci sırada yer aldı;  T ~ sus4
  Fonksiyondan ÖNCE bir sayı üst notadır: Üstte G bulunan 5T = C akoru. Bastan SONRA bir sayı: 5T18. = G üstte, C3 basta. İşlevden sonraki rakamlar bunun yerine bası seçer: T. kök, T, üçüncü, T : beşinci, T ; yedinci. Ritim fonksiyonun ardından gelir: T - yarım notadır, D '- yarım nota G7, T_ sekizliktir. TSD üç akordur (T, S, D). Yalnızca DD ve SS bir harfi tekrarlar.
- Akıllı seslendirme (isteğe bağlı, ayarlar satırı): <voicing=full>, editörün işlevler için akıcı ses yönlendirmesini seçmesine olanak tanır. Yazılı üst notalar ve baslar asla hareket etmez.

=== 7. şarkı sözleri ===
- Müzik kadrosunu bir şarkı sözü dizisi takip ediyor: <s> için <ly:s>, <1> için <ly:1>, <rh> için <ly:rh>.
- Nota başına bir hece, boşluklarla ayrılmış. Müzikle tamamen aynı ölçü çizgilerini koruyun.
- Bir sözcüğün hecelerini, sonuncusu hariç her bölümden sonra bir tire işaretiyle birleştirin: Günaydın, güzel.
- _ önceki heceyi bir notanın (melisma) üzerinde tutar. * Bir notayı atlar (hece yok).
- Sayım: Her ölçüdeki heceler + _ + * = o ölçüdeki notaların sayısı (dinlenenler ve bağlı ikinci notalar sayılmaz).
- Korece, Japonca ve Çince: nota başına bir karakter, boşluklarla ayrılmış: <ly:s> 아 침 해 가 |
- İkinci ayet: <ly2:s>. Müzikal kadrosunun üzerindeki sözler: <ly^:s>.
- Uzun bir şarkı sözü satırı kapalıysa birkaç satıra sarılabilir: <ly:s> ... </ly:s>

=== 8. AKOR ETİKETLERİ, METİN, PEDAL (sessiz satırlar) ===
- Bir müzik kadrosunun üzerindeki akor etiketleri: <ch:s> [C] | [F] [C] | [G7] - - [C] | Bir ölçü içinde tek başına akorlar onu eşit olarak böler ( [F] [C], 4/4 = vuruşlarında 1 ve 3). - veya ritim işaretleriyle nota ritmini kullanırlar (her akor bir çeyrektir, her biri - onu bir çeyrek daha fazla tutar). <ch> satırı sessizdir: akorları duymak için bunları bir müzik kadrosuna yazın.
- Skordaki metin: <tx> rit. </tx>, bir müzikal kadro hattının hemen altında kendi hattında (bu hattın ilk ölçüsünde gider) veya <tx> <m5> bir tempo </tx> (5 ölçüsünde).
- Sustain pedalı: <pd:rh> P - - * | nota başına bir işaret: P tuşuna basın, * notadan sonra bırakın, - değişiklik yok.

=== 9. BİÇİM: EKSİK ÖLÇÜ, TEKRARLAR VE DOLAPLAR ===
- Eksik ölçü: <m0> yalnızca eksik ölçüdeki notaları içerir. <m1> ilk tam ölçüyü başlatır.
- Tekrar: Başlangıçta |:, sonunda :|. Üç tekrar geçişi: :|*3. Tek ölçü çizgisi için |, çift ölçü çizgisi için || kullanın. Bu gösterim son ölçü için de geçerlidir. İstekte son ölçü çizgisinin türü belirtilmişse ona uyun.
- Birinci ve ikinci sonlar: İlk sonun başladığı yere |> yazın (ölçü çizgilerinin yerine geçer) ve ilk sonu :| ile bitirin. İkinci son, :|'ten hemen sonra, HİÇBİR ekstra işaret olmadan başlar. Tek ölçülü ikinci sonun daha fazlasına ihtiyacı yoktur; daha uzun bir ikinci son >| ile bitiyor. İkinci sonun ilk notasındaki ~ nota bağı, |>'ten önce yazılan notanın devamı niteliğindedir.
- Bir ölçü içinde tek başına % önceki ölçüyü tekrarlar.
- Bir pasaj için oktav işareti: Notalardan önce <+8> (8va) veya <-8> (8vb), geri dönmek için <+0>.

=== 10. İFADE ===
- Cümle bağı: iki veya daha fazla notanın etrafında tek yıldız: * 1_2_ 3 *.
- Ön ekler, işaretledikleri notanın, akorun veya işlevin hemen önünde boşluk olmadan durur:
    {st} kesik kesik   {te} tenuto   {ac} aksanı   {ma} marcato   {fe} fermatası
    {pp} {p} {mp} {mf} {f} {ff} dinamikleri   Parantez içinde {(p)} editoryal dinamiği
    {2}1 ek not 2, 1'ten önce   {tr}3 tril   {mo}3 mordan   {tm}1 tremolo   {ap}[531] arpej
  Önek yığını: {mf}{st}1, {p}*1_2_ 3 *.
- Nefes işareti veya duraklama: nefesten SONRA notanın önüne yazın: 3 {br}4, 3 {cs}4.
- Tokalar: {cr} ilk notadan önce, {/cr} durduğu notadan önce: {p}{cr}1 2 3 {/cr}{f}4. {dim} ve {/dim}. ile aynı işlemi azaltın {cr}'i {/dim}. ile asla kapatmayın
- Tek nota vurguları: {sf} {sfz} {fp}. Dönüş: {tn}5. Dinlenme sırasında Fermata veya dinamik: {fe}0, {f}0.
- Aralıklar: Son notadan sonraki daha yakın nokta, aşağıdakiler arasındaki her notayı işaretler: {st}1 2 3 4 {/st} (ayrıca {te} {ac} {ma}). Yakınlaştırıcı olmadan bir önek yalnızca bir notayı işaretler. Dinamiklerin daha yakını yok.
- İşaret notaları (çalınır, söylenmez, örneğin vokal müzik kadrosundaki giriş): {cu-}5 6 7 19 {/cu-}. Şarkı sözleri onları atlıyor.

=== 11. GİTAR TAB ===
- Bir çizgi üzerinde tek başına <guitar>, ardından akor şekilleriyle <tb:g1>.
- Bir şekil, EN DÜŞÜK'ten (6'ncı, düşük E ) YÜKSEK'e (1'inci, yüksek E ) kadar altı diziyi listeler:
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - = dizisi çalınmadı. x = o tel üzerinde sessiz, vurmalı bir vuruş (nadir). Çalınmayan dizeler için - kullanın. Perdeler 10 ve 11, A ve B'tir: {--AB00}.
- Süre şekli takip eder: {022000}--- tam bir notadır, {022000}- yarım notadır.
- TAB sırası gitar kısmıdır: notasyonu ve TAB'i yazdırır ve ses verir. Aynı akorları <g> müzik personeli satırına da yazmayın.

=== 12. DAVULLAR ===
- Bir hatta tek başına <drum>, ardından <d>.
- k kick, s trampet, x kapalı hi-hat, o açık hi-hat, c çarpışma, r ride, h yüksek tom, m orta tom, l düşük tom. Büyük harf = vurgusu. [kx] = kick ve hi-hat bir arada. Notalarla aynı ritim işaretleri. 0 = dinlenme.
- 4/4'teki temel rock ritmi (sekiz sekizlik = 4 vuruşları):
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |

=== 13. ASLA YAZMA ===
<title="..."> <composer="..."> <tab> </+8> **...** :|x3 # comments <C:s1> <L> </s> </1> </d>
{<} {>} {/p} {/f}, note letters for pitches, a music line without a staff tag.

=== 14. KONTROL LİSTESİ (cevap vermeden önce bunu yapın) ===
1. Ayarlar satırı mevcut: tempo, zaman işareti, tonalite; m ile küçük bir tonalite yazılır.
2. Her müzik serisi kendi müzik personeli etiketiyle başlar; <p>, <guitar> ve <drum> kendi hatlarında tek başına duruyor.
3. HER müzik kadrosunun HER ölçüsünün vuruşlarını sayın: her biri zaman işaretine eşittir (yalnızca <m0> daha kısa olabilir).
4. Bir sistemin tüm müzik notaları aynı sayıda ölçüye sahiptir; her ölçü | ile biter.
5. Kayıtlar: bas ve sol el 8 veya 88'i kullanır (<p> altındaki çıplak işlevlerin sol el için hiçbirine ihtiyacı yoktur); sesler menzil içinde kalır; soprano alto'nun üstünde tenor'un üstünde bas'ın üstünde.
6. minör tonalite: doğal minör için 3b 6b 7b; 7 yalnızca öncü tonu istediğiniz yerde.
7. Şarkı Sözleri: Her ölçüde heceler (_ ve * ile) = notaları. Müzikle aynı ölçü çizgileri.
8. TAB şekilleri, çalınmayan dizeler için en düşük dize başta olmak üzere tam olarak altı karaktere sahiptir.
9. Tekrarlar: |: ... |> ilk son :| ikinci son. İkinci bitişten önce |> yok.
10. 13 bölümünden hiçbir şey yok.

=== 15. TAM ÖRNEKLER (tümü TonalScript motor tarafından kontrol edilmiştir) ===

Şarkı sözleri ve akorları olan şarkı (G majör, 3/4: = 3 vuruşlarının her ölçüsü):
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

A minör piyano (8 ve 88 ile sol el; 7 = G#, ana ton):
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Sol el ile fonksiyon olarak yazılan piyano melodisi (melodinin altında otomatik olarak seslendirilir):
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

D majörde dört bölümlü koro (V-I ile biten):
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

E minör grup: söylenen melodi, gitar TAB, davul:
<tempo=96> <4/4> <1=Em>
<m1>
<s> <vocal> 1 3b 5 3b | 4_ 3b_ 2 1- | 5 5 6b 5 | 2- 0 0 |
<ly:s> Walk- ing in the | rain to- night, my | friend, the lights are | gone |
<guitar>
<tb:g1> {022000}--- | {-32010}--- | {320003}--- | {--0232}--- |
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ | [kx]_ x_ [sx]_ x_ [cx]_ x_ [sx]_ x_ |

Eksik ölçü, tekrar, birinci ve ikinci dolap:
<tempo=100> <4/4> <1=C>
<m0>
<1> 5 |
<m1>
<1> |: 1 2 3 4 | 5- 3 1 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||

Barok süreklilik (yazılı bir bas üzerinden çalışır):
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

6/8 cinsinden ifade (B -düz majör; her biri = iki noktalı çeyreği ölçer):
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
~~~

## İpuçları

- Daha uzun parçalar için 'ten teker teker bir şey isteyin. 'ten daha uzun parçalar için: önce melodi, sonra akorlar, sonra eşlik.
- Tonaliteyi, zaman işaretini ve uzunluğu adlandırın: *" 8, 3/4, D major'da ölçülür"*.
- Mevcut TonalScript'i yapıştırın ve neyin saklanacağını söyleyin: *"Melodiyi koruyun; <b>'e bir bas hattı ekleyin "*.
- Editör bir satırı bildirirse mesajı asistana geri yapıştırın ve ondan yalnızca o satırı düzeltmesini isteyin.
- Bilgi istemi sayıları (ölçek dereceleri) yazar. Sonucu nota adlarıyla okumak veya düzenlemek için düzenleyiciyi cde ( `c d e f g a h`, B için `h` ile ) olarak değiştirin; müzik aynı kalıyor.
- Tam referans [TonalScript sözdizimi](../grammar/GRAMMAR.tr.md)'tir.

---

Bu istem [MIT License](../LICENSE) altında yayınlanmıştır. Bunu bir asistanda kullanmak herhangi bir atıf gerektirmez; bir kopyasını veya uyarlamasını yayınlıyorsanız, telif hakkı bildirimini ve lisans metnini saklayın.
