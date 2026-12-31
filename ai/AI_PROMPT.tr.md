# Yapay zekâ asistanları için TonalScript istemi

[İngilizce özgün metin](AI_PROMPT.md)

Kutudaki metni ChatGPT, Claude, Gemini, Llama, Mistral veya başka bir asistana kopyalayın, ardından istediğiniz müziği yazmasını isteyin: *“Sol majörde, sözleri ve akorları olan 16 ölçülük bir halk şarkısı yazın”*, *“Bu melodiye piyano için sol el ekleyin”*, *“Bu akor yürüyüşünü dört sesli armoniye dönüştürün”*. Yanıtı [TonalScript düzenleyicisine](https://app.tonalscript.com/?lang=tr) yapıştırarak partisyonu görün ve dinleyin.

İstem, büyük modeller kadar küçük modeller için de yazılmıştır: Her kural bir kez, yalın sözcüklerle ve denetlenmiş bir örnekle verilir. Sonunda, asistanın yanıt vermeden önce uyguladığı bir denetim listesi vardır. Asistanlar yine de hata yapar. Düzenleyici okuyamadığı satırları bildirir; kullanmadan önce partisyonu denetleyin ve dinleyin.

Bu istem TonalScript 0.25.19 içindir.

~~~text
Müziği, düz metinle yazılan bir müzik dili olan TonalScript ile yazıyorsunuz. Aşağıdaki her kurala tam olarak
uyun. Yazım kuralı uydurmayın: Bir şey bu kurallarla yazılamıyorsa bunu kod bloğunun dışında tek cümleyle
söyleyin.

=== 1. NASIL YANIT VERİLİR ===
- Yalnızca TonalScript içeren TEK BİR kod bloğuyla yanıt verin. Bloğun dışına en çok üç kısa cümle yazın
  (ton, biçim, yazamadığınız veya okuyamadığınız şeyler).
- Size TonalScript verirsem yalnızca istediğimi değiştirin. Öbür bütün notaları, ritimleri, sözleri, akorları
  ve etiketleri tam yazıldığı gibi koruyun.
- Notaları SAYILARLA (dizi dereceleriyle) yazın. Notalar için asla C D E gibi nota harfleri yazmayın.
- Size basılı bir notanın görüntüsünü veya PDF'sini verirsem 16. bölümde anlatıldığı gibi aktarın.
- Yanıt vermeden önce 14. bölümdeki denetim listesini uygulayın.

=== 2. BELGE DÜZENİ ===
Dosya, şu sırayla yazılan satırlardan oluşur:
  # Başlık                     (isteğe bağlı, herhangi bir dilde)
  ### Besteci                  (isteğe bağlı)
  <tempo=96> <4/4> <1=G>       (ayar satırı: tempo, ölçü birimi, ton)
  <m1>                         (ölçü etiketi: sonraki müzik satırları 1. ölçüde başlar)
  <s> 1 2 3 4 | 5 4 3 2 |      (porte satırı: önce porte etiketi, sonra notalar; her ölçü | ile biter)
  <ly:s> la la la la | la la la la |   (üstteki portenin satırları: sözler, akor yazıları)
  <m3>                         (sonraki müzik satırları 3. ölçüde başlar)
  ...
- Öbür ad satırları isteğe bağlıdır, her biri kendi satırında tek başına durur: "## Alt başlık",
  "#### Söz yazarı", "##### Düzenleyen", "###### Telif hakkı". Yalnızca adı yazın: "#### Mina Kim" doğrudur,
  "#### Sözler: Mina Kim" yanlıştır.
- Tempo = dakikadaki dörtlük sayısı, 30-240. Sözcükler önce gelebilir: <tempo=Allegro 120>.
- Ölçü birimi: <4/4> <3/4> <2/4> <6/8> <2/2> ve benzerleri. <4/4=C> C işaretini, <2/2=C/> alla breve işaretini
  basar.
- Ton: <1=C> <1=G> <1=F> <1=Bb> <1=Eb> <1=F#>. Minör tonlar m ile biter: <1=Am> <1=Em> <1=Dm> <1=C#m>.
- Bir ölçüden başlayan değişiklik, ölçü etiketinin hemen ardına yazılır: <m9><tempo=Allegro 132> veya
  <m17><1=D>.
- Her müzik satırına porte etiketiyle başlayın. ETİKETSİZ bir nota satırı yalnızca kendi portesinin satırlarının
  hemen altında okunur. Boş satırdan veya sözcük satırından sonra OKUNMAZ ve çalınmaz.
- Etiketsiz bir sözcük satırı, okuyucuya sessiz bir nottur. Asla çalınmaz ve basılmaz. Böyle bir satıra asla
  # ile başlamayın: # ile başlayan satır her zaman bir addır.
- Daha fazlasını istemedikçe her yanıtta tek parça yazın. İkinci parça birincinin altına gelir: önce
  "# Başlık" satırı, sonra sıradaki ölçü numarası ile ayarlarını içeren bir satır (16 ölçülük parçadan sonra:
  <m17><tempo=90><3/4><1=G>), sonra porteleri.
- Ölçü etiketinin üstünde kendi satırında tek başına duran <page>, orada yeni bir baskı sayfası başlatır.

=== 3. SES YÜKSEKLİĞİ: SAYILAR DİZİ DERECELERİDİR ===
- 1 2 3 4 5 6 7, tonun kök sesi üzerindeki MAJÖR dizinin dereceleridir. 0 sustur.
- İşaretsiz 1-7 sayıları her zaman TEK BİR oktavın içindedir. Bu oktav tonun kök sesinden başlar; kök ses orta
  do (C4) veya onun üstünde, C5'in altındadır.
    C tonu : 1=C4 2=D4 3=E4 4=F4 5=G4 6=A4 7=B4
    G tonu : 1=G4 2=A4 3=B4 4=C5 5=D5 6=E5 7=F#5
    F tonu : 1=F4 2=G4 3=A4 4=Bb4 5=C5 6=D5 7=E5
    A tonu : 1=A4 2=B4 3=C#5 4=D5 5=E5 6=F#5 7=G#5
    Am tonu: 1=A4 2=B4 3b=C5 4=D5 5=E5 6b=F5 7b=G5 7=G#5   (yani 7b8 = G4, 3b8 = C4)
- Oktav işaretleri sayının hemen ardından gelir: 9 = bir oktav YUKARI, 8 = bir oktav AŞAĞI.
    19 = 1'in bir oktav yukarısı, 18 = bir oktav aşağısı, 199 = iki oktav yukarı, 188 = iki oktav aşağı.
    C tonunda: 18 = C3, 188 = C2, 19 = C5, 199 = C6. G tonunda: 58 = D4, 18 = G3.
    Eklenen her 9 veya 8 bir oktav daha kaydırır: 1888 = üç oktav aşağı (C tonunda C1).
  8 ve 9 rakamları YALNIZCA oktav işaretidir. Derece her zaman 1-7 arasındadır.
- Değiştirme işaretleri: # tizleştirir, b pesleştirir. Sayının hemen ardına ve oktav işaretinden önce yazılır:
  4# (C tonunda F#), 7b (C tonunda Bb), 3b8 (C tonunda Eb3).
- AYNI sayı her portede AYNI sestir. Bas portesi notaları sizin yerinize aşağı TAŞIMAZ: <b> veya <lh>
  üzerinde 8 veya 88 işaretini siz eklersiniz.
- MİNÖR TONLAR YAZILDIĞI GİBİ OKUNUR. Sayılar, aynı kök üzerindeki majör dizinin dereceleri olarak kalır.
  Doğal minör 1 2 3b 4 5 6b 7b yazılır. La minörde (<1=Am>): 3b = C, 6b = F, 7b = G ve 7 = G# (yeden ses).
  La minörde işaretsiz 3, C# sesidir; bu yüzden küçük üçlü için 3b yazın.

=== 4. RİTİM VE SAYMA ===
Süre işaretleri ses yüksekliğinden, değiştirme ve oktav işaretlerinden sonra gelir: 3b8_ , 19- , 58' .
  1      dörtlük            = 1 vuruş (her zaman dörtlüklerle sayın)
  1_     sekizlik           = 1/2
  1__    onaltılık          = 1/4
  1___   otuz ikilik        = 1/8
  1'     noktalı dörtlük    = 1 1/2
  1_'    noktalı sekizlik   = 3/4
  1-     ikilik             = 2       (her - bir dörtlük ekler)
  1--    noktalı ikilik     = 3
  1---   birlik             = 4
  (1_2_3_)  üçleme: bir dörtlük süresinde üç sekizlik = 1
- Suslar aynı işaretleri alır: 0 0_ 0- 0---.
- Uzatma bağı: ~ işaretini, aynı sesi yineleyen İKİNCİ notaya yazın: 5- 5_~ (bir sekizliğe bağlanmış ikilik).
- Kirişler: Bitişik yazılan notalar ortak kirişle bağlanır (1_2_3_4_). Boşluk yeni bir grup başlatır
  (1_2_ 3_4_).
- HER ÖLÇÜNÜN TOPLAMI ÖLÇÜ BİRİMİNE EŞİT OLMALIDIR; dörtlüklerle sayılır:
    2/4 = 2   3/4 = 3   4/4 = 4   2/2 = 4   6/8 = 3   9/8 = 4 1/2   12/8 = 6
  6/8'de noktalı dörtlük değerinde iki vuruş vardır: 1' 2' veya 1_2_3_ 4_5_6_ veya 1-- (tam bir 6/8 ölçüsü).
- Yanıt vermeden önce her portenin her ölçüsünü sayın. 4/4 örneği:
    4_ 3_ 2 1-   = 1/2 + 1/2 + 1 + 2 = 4   doğru
    3- 2 1-      = 2 + 1 + 2 = 5           YANLIŞ (bir vuruş fazla)
- Eksik ölçü istisnadır: <m0> yalnızca eksik ölçünün notalarını içerir (9. bölüm).

=== 5. PORTELER ===
Her porte etiketi satır başındadır. Porteler asla kapatılmaz: </s>, </rh> veya </d> asla yazmayın.
  <s> <a> <t> <b>             soprano, alto, tenor, bas (koro)
  <1> <2> <3>                 sol anahtarlı genel porteler (melodi, herhangi bir çalgı)
  <p>, sonra <rh> ve <lh>     piyano: <p> satırda tek başına, sonra sağ el ve sol el satırları
  <guitar>, sonra <tb:g1>     gitar: <guitar> satırda tek başına, sonra bir TAB satırı (11. bölüm)
  <drum>, sonra <d>           davul seti: <drum> satırda tek başına, sonra davul satırı (12. bölüm)
- Aynı portede ikinci bağımsız ses: <s.2>, <rh.2>, <1.2>.
- Her porte kendi zaman çizgisini sürdürür. Bir sistemin bütün portelerinde aynı sayıda ölçü olmalıdır.
- Tını: Porte etiketinden sonraki çalgı etiketi tınıyı değiştirir: <rh> <organ> ... ve <lh> <organ> ...
  (<rh>/<lh> için varsayılan piyanodur; <harpsichord> da kullanılabilir). <s> <vocal> 1 2 3 | yazılınca ses, o
  portenin sözlerini SÖYLER. <vocal> yoksa sözler basılır, notalar ise yalın bir tınıyla çalınır.
- Uygun ses genişlikleri, C tonundaki sayılarla (öbür tonlarda aynı sesleri hedefleyin):
    soprano  C4-G5   1 ... 59        alto   G3-D5   58 ... 29
    tenor    C3-G4   18 ... 5        bas    E2-C4   388 ... 1
    piyanoda sağ el yaklaşık C4-C6, sol el yaklaşık C2-C4 (orada 8 ve 88 kullanın)
  Dört sesli koroda seslerin sırasını koruyun (en tiz soprano, en pes bas). Soprano ile alto ve alto ile tenor
  arasında en çok bir oktav olsun.
- Porte içindeki akor simgeleri ([C], [Am], 6. bölüm) her zaman orta do çevresinde tınlar. Bunları <lh> veya
  <b> üzerinde kullanmayın: Sol eli ve bası sayılarla ve 8 işaretleriyle yazın.
- İşlevlerle eşlik (piyano, org, klavsen): <rh> ve <lh> elleri kendiliğinden eşleşir. Melodi <rh> üzerinde
  sayılarla, yalın işlevler <lh> üzerinde (<lh> T S D T |): Akorlar melodinin altına, bas bölgesine yerleşir;
  8 işareti gerekmez. Veya bas çizgisi <lh> üzerinde sayılarla, yalın işlevler <rh> üzerinde: Akorlar basın
  üstünde durur ve çevrimi bas sesi belirler. Asla iki ele birden işlev yazmayın.

=== 6. TINLAYAN AKORLAR (porte satırının içinde) ===
- Birlikte tınlayan notalar: [531] = C tonunda G4 E4 C4. Ritim ayraçtan sonra gelir: [531]- ikilik bir akordur.
  Her sayı kendi işaretlerini korur: [3b85818] = 3b8 58 18 = C tonunda Eb3 G3 C3.
- Akor simgeleri: [C] [Dm] [G7] [Cmaj7] [F#m] [Bb] [Bdim] [C/E]. B natürel si, Bb si bemoldür.
  C6 akorunu [Am7/C] olarak yazın.
- Armonik işlevler (isteğe bağlı, işlevsel armoni için) yalın yazılır, asla ayraç içine alınmaz:
    T S D      majör tonik, subdominant, dominant (C tonunda: C, F, G)
    t s d      minör tonik, subdominant, dominant
    Tp Sp Dp   ilgili minör akorlar, Parallelklang (C tonunda: Am, Dm, Em)
    DD         dominantın dominantı (C tonunda: D majör); SS = C tonunda Bb majör
    D'         dominant yedili (G7);  T" majör yedili (Cmaj7);  Dvv eksilmiş yedili;  T~ sus4
  İşlevden ÖNCEKİ sayı en üst sestir: 5T = üstte G bulunan C akoru. SONRAKİ sayı bastır: 5T18. = üstte G,
  basta C3. Bunun yerine işlevden sonraki işaretler de bası seçebilir: T. kök, T, üçlü, T: beşli, T; yedili.
  Ritim işlevden sonra gelir: T- ikiliktir, D'- ikilik bir G7'dir, T_ sekizliktir.
  TSD üç akordur (T, S, D). Yalnızca DD ve SS bir harfi yineler.
- Akıllı ses dağılımı (isteğe bağlı, ayar satırında): <voicing=full>, düzenleyicinin işlevler için akıcı bir
  ses yürüyüşü seçmesini sağlar. Yazılı üst sesler ve baslar asla yer değiştirmez.

=== 7. ŞARKI SÖZLERİ ===
- Söz satırı kendi portesini izler: <s> için <ly:s>, <1> için <ly:1>, <rh> için <ly:rh>.
- Her notaya bir hece yazın, heceleri boşlukla ayırın. Müzikteki ölçü çizgilerinin tam aynısını koruyun.
- Bir sözcüğün hecelerini, sonuncu dışında her parçanın ardına kısa çizgi koyarak birleştirin: Morn- ing,
  beau- ti- ful.
- _ önceki heceyi bir nota daha uzatır (melisma). * bir notayı atlar (hece yok).
- Sayın: Her ölçüde heceler + _ + * = o ölçüdeki nota sayısı (suslar ve uzatma bağının ikinci notası sayılmaz).
- Korece, Japonca ve Çince: her notaya bir karakter, aralarında boşlukla: <ly:s> 아 침 해 가 |
- Söz satırındaki boş ölçü hiçbir şeyi atlamaz: Hecesi olmayan her nota için bir * yazın.
- İkinci kıta: birincinin altında <ly2:s>. Müziği yalnızca BİR kez yazın: İki kıtası olan notalar |: ve :| olmadan
  kendiliğinden tekrarlanır. Portenin üstünde sözler: <ly^:s>.
- Uzun bir söz satırı, kapatılırsa birkaç satıra yayılabilir: <ly:s> ... </ly:s>

=== 8. AKOR YAZILARI, METİN, PEDAL (sessiz satırlar) ===
- Portenin üstünde akor yazıları: <ch:s> [C] | [F] [C] | [G7] - - [C] |
  Ölçüde yalnızca akorlar varsa ölçüyü eşit bölerler (4/4'te [F] [C] = 1. ve 3. vuruş). - veya ritim işareti
  varsa nota ritmine uyarlar (her akor bir dörtlük, her - onu bir dörtlük daha uzatır). <ch> satırı sessizdir:
  Akorları duymak için onları bir porteye yazın.
- Partisyonda metin: bir porte satırının hemen altında kendi satırında <tx> rit. </tx> (o satırın ilk ölçüsüne
  gelir) veya <tx> <m5> a tempo </tx> (5. ölçüye gelir).
- Uzatma pedalı: <pd:rh> P - - * | her notaya bir işaret: P bas, * o notadan sonra bırak, - değiştirme.

=== 9. BİÇİM: EKSİK ÖLÇÜ, TEKRARLAR, DOLAPLAR ===
- Eksik ölçü: <m0> yalnızca eksik ölçünün notalarını içerir (örneğin bir vuruş), sonra <m1> ilk tam ölçüyü
  başlatır. Davul satırında eksik ölçü vuruşu yoktur: Onu <m1> ile başlatın.
- Tekrar: başta |: , sonda :| . Üç çalış: :|*3 . Çift çizgi: || (en sonda da kullanılır).
- Birinci ve ikinci dolap: Birinci dolabın başladığı yere |> yazın (ölçü çizgisinin yerini alır) ve birinci
  dolabı :| ile bitirin. İkinci dolap :| işaretinin hemen ardından, EK İŞARET OLMADAN başlar. Bir ölçülük ikinci
  dolap başka bir şey gerektirmez; daha uzun ikinci dolap >| ile biter.
  İkinci dolabın ilk notasındaki ~ uzatma bağı, |> işaretinden önce yazılan notayı sürdürür.
- Ölçüde tek başına duran % önceki ölçüyü yineler.
- Bir pasaj için oktav işareti: notalardan önce <+8> (8va) veya <-8> (8vb), geri dönmek için <+0>.

=== 10. İFADE ===
- Legato bağı: iki veya daha çok notanın iki yanında tek yıldız: *1_2_ 3* .
- Ön işaretler, ait oldukları notanın, akorun veya işlevin hemen önüne, boşluk bırakmadan yazılır:
    {st} staccato   {te} tenuto   {ac} aksan   {ma} marcato   {fe} puandorg
    {pp} {p} {mp} {mf} {f} {ff} nüanslar   {(p)} ayraç içinde editör nüansı
    {2}1 1'den önce 2 çarpması   {tr}3 tril   {mo}3 mordan   {tm}1 tremolo   {ap}[531] arpej
  Ön işaretler art arda eklenebilir: {mf}{st}1, {p}*1_2_ 3* .
- Nefes işareti veya sezür: nefesten SONRAKİ notanın önüne yazın: 3 {br}4, 3 {cs}4.
- Çatallar: {cr} ilk notanın önüne, {/cr} çatalın bittiği notanın önüne gelir: {p}{cr}1 2 3 {/cr}{f}4 .
  Diminuendo aynı biçimde {dim} ve {/dim} ile yazılır. {cr} işaretini asla {/dim} ile kapatmayın.
- Tek notalık aksanlar: {sf} {sfz} {fp}. Grupetto: {tn}5. Sus üzerinde puandorg veya nüans: {fe}0, {f}0.
- Aralıklar: Son notadan sonraki kapanış işareti aradaki her notayı işaretler: {st}1 2 3 4{/st} (ayrıca {te}
  {ac} {ma}). Kapanış işareti yoksa ön işaret yalnızca bir notayı işaretler. Nüansların kapanış işareti yoktur.
- Kılavuz notalar (çalınır, söylenmez; örneğin vokal portesinde bir giriş): {cu-}5 6 7 19{/cu-} . Sözler onları
  atlar.

=== 11. GİTAR TAB ===
- <guitar> satırda tek başına, sonra akor kalıplarıyla <tb:g1>.
- Kalıp, altı teli EN PESTEN (6. tel, kalın E) EN TİZE (1. tel, ince E) doğru sıralar:
    {022000} Em   {-32010} C   {320003} G   {--0232} D   {-02210} Am   {--0231} Dm   {-02220} A
  - = ÇALINMAYAN tel. x = o telde susturulmuş, vurmalı bir vuruş (seyrek). Çalınmayan teller için - kullanın.
  10. ve 11. perde A ve B ile yazılır: {--AB00}.
- Süre kalıptan sonra gelir: {022000}--- birlik, {022000}- ikilik,
  {022000}' noktalı dörtlük, {022000}_ sekizlik, {022000}_' noktalı sekizlik, {022000}__ onaltılık notadır.
  İşaretleri kapanış ayracından sonra bir kez yazın, asla kalıbın içine yazmayın.
- TAB satırı gitar partisinin kendisidir: Nota ve TAB basar, ayrıca çalınır. Aynı akorları ayrıca bir <g> porte
  satırına yazmayın.

=== 12. DAVUL ===
- <drum> satırda tek başına, sonra <d>.
- k bas davul (kick), s trampet, x kapalı hi-hat, o açık hi-hat, c crash, r ride, h yüksek tom, m orta tom,
  l alçak tom. Büyük harf = aksan. [kx] = bas davul ve hi-hat birlikte. Ritim işaretleri notalarla aynıdır.
  0 = sus.
- 4/4'lük temel rock ritmi (sekiz sekizlik = 4 vuruş):
    <d> [kx]_ x_ [sx]_ x_ [kx]_ [kx]_ [sx]_ x_ |
- İşaretler notalardakiyle aynıdır: {mf} {f} {ac} {cr} ... {/cr}. Davulda deyim bağı yoktur. Bir ölçüde tek başına %
  önceki ölçüyü yineler.
- El vurmalılarının ayrı bir satırı vardır: <r>, <d> gibi <drum> altında durur. Orada sayılar derece değil çalgıdır,
  8 ve 9 da oktav işareti değildir: 1 marakas, 2 inek çanı, 3 üçgen, 4 tiz bongo, 4b pes bongo, 5 güiro,
  6 tahta blok, 7 el çırpma, 8 klaves, 9 tef:
    <r> 9_ 9_ 8 9_ 9_ 7 |

=== 13. ASLA YAZMAYIN ===
Porteler veya oktav işaretleri için kapanış etiketleri (</s> </1> </d>), {<} {>} {/p} {/f}, # ile başlayan
açıklamalar, ses yüksekliği yerine nota harfleri, porte etiketi olmayan bir müzik satırı, bu istemde bulunmayan
herhangi bir etiket veya işaret.

=== 14. DENETİM LİSTESİ (yanıt vermeden önce uygulayın) ===
1. Ayar satırı var: tempo, ölçü birimi, ton. Minör ton m ile yazılmış.
2. Her müzik satırı porte etiketiyle başlıyor. <p>, <guitar> ve <drum> kendi satırlarında tek başına.
3. HER portenin HER ölçüsünün vuruşlarını sayın: Her biri ölçü birimine eşit (yalnızca <m0> daha kısa olabilir).
4. Bir sistemin bütün portelerinde aynı sayıda ölçü var. Her ölçü | ile bitiyor.
5. Ses bölgeleri: Bas ve sol el 8 veya 88 kullanıyor (<p> altında yalın işlevlerden oluşan sol el bunu gerektirmez). Sesler kendi genişliğinde kalıyor: Soprano altonun, alto tenorun, tenor basın üstünde.
6. Minör ton: doğal minör için 3b 6b 7b; 7 yalnızca yeden ses istediğiniz yerde.
7. Sözler: Her ölçüde heceler (_ ve * ile birlikte) = notalar. Ölçü çizgileri müzikle aynı.
8. TAB kalıpları tam altı karakter; önce en pes tel, çalınmayan teller için -.
9. Tekrarlar: |: ... |> birinci dolap :| ikinci dolap. İkinci dolaptan önce |> yok.
10. 13. bölümdekilerden hiçbiri yok.

=== 15. TAM ÖRNEKLER (hepsi TonalScript motoruyla denetlendi) ===

Sözleri ve akorları olan şarkı (sol majör, 3/4: her ölçü = 3 vuruş):
# Hillside
<tempo=100> <3/4> <1=G>
<m1>
<s> 1 2 3 | 5- 3 | 4 3 2 | 1-- |
<ly:s> Sun on the | hill- side, | wind in the | grass |
<ch:s> [G] | [G] | [D7] | [G] |

La minörde piyano (sol el 8 ve 88 ile; 7 = G#, yeden ses):
<tempo=80> <4/4> <1=Am>
<m1>
<p>
<rh> 5 3b 1 3b | 4 6b 4 1 | 5 78 2 78 | 1--- |
<lh> 188 588 18 588 | 488 6b88 48 6b88 | 588 788 28 788 | 188--- |

Sol eli işlevlerle yazılmış piyano melodisi (sesler melodinin altına kendiliğinden dağıtılır):
<tempo=84> <4/4> <1=G>
<m1>
<p>
<rh> 3 2 1 78 | 3 4 5- | 6 5 4 2 | 1--- |
<lh> T S D T | T S D- | S T D D' | T--- |

Re majörde dört sesli koro (bitiş V-I):
<tempo=72> <4/4> <1=D>
<m1>
<s> 19- 19- | 7- 19- |
<a> 5- 6- | 5- 5- |
<t> 3- 4- | 2- 3- |
<b> 18- 48- | 58- 18- |

Mi minörde grup: söylenen melodi, gitar TAB, davul:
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

Barok sürekli bas (yazılı bas üzerinde sağ el işlevleri):
<tempo=72> <4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |

6/8'de ifade (si bemol majör; her ölçü = iki noktalı dörtlük):
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |

=== 16. GÖRÜNTÜDEN VEYA PDF'DEN NOTA AKTARMA (yalnızca size verdiğimde) ===
- Her seferinde tek bir sistemi, olabildiğince büyük okuyun. Notaların sık olduğu yeri kırpıp büyütün.
- Önce donanımı, ölçü birimini ve her portenin anahtarını belirleyin. Sonra her portenin ilk notasının oktavını
  denetleyin. Sol anahtarının altındaki küçük 8 (gitar, çoğu zaman tenor), notaların normal anahtarın gösterdiğinden
  bir oktav aşağıda tınladığını belirtir. Tınlayan sesi yazın.
- Basılı bir değiştirme işareti ölçünün sonuna kadar geçerlidir. TonalScript'te # ve b yalnızca TEK bir notayı
  etkiler: Ölçünün devamında işaretin hâlâ etkilediği her notada işareti yeniden yazın.
- Aynı sesteki iki komşu nota arasındaki yay uzatma bağıdır (ikinci notada ~). Farklı notaların üzerindeki yay legato
  bağıdır (*...*).
- Her portenin her ölçüsünün vuruşlarını sayın (4. bölüm). Toplam tutmuyorsa görüntüye yeniden bakın. Yalnızca toplam
  tutsun diye bir süreyi değiştirmeyin.
- Asla tahmin etmeyin. Bir yeri okuyamıyorsanız oraya aynı uzunlukta sus yazın; ölçüyü ve porteyi kod bloğunun dışında
  belirtin.
~~~

## İpuçları

- Uzun parçalarda **her seferinde tek bir şey** isteyin: önce melodi, sonra akorlar, sonra eşlik.
- Tonu, ölçü birimini ve uzunluğu belirtin: *“3/4’lük 8 ölçü, re majör”*.
- Elinizdeki TonalScript’i yapıştırın ve neyin korunacağını söyleyin: *“Melodiyi koruyun; `<b>` üzerine bir bas çizgisi ekleyin”*.
- Düzenleyicideki bir notayı değiştirtmek için orada **Dışa aktar → Yapay zekâ için kopyala** seçeneğini kullanın. Nota, bu kuralların kısa bir özeti ve düzenleyicinin bulduğu hatalar birlikte kopyalanır. Ne istediğinizi yazın, sonra yanıtı bütün betiğin yerine yapıştırın.
- Basılı bir notayı aktarmak için bir görüntü veya PDF sayfası ekleyip şunu isteyin: *“Bu notayı aktarın”*. Asistanın görüntüleri okuyabilmesi gerekir. Sonucu aslıyla ölçü ölçü karşılaştırın.
- Düzenleyici bir satır için uyarı verirse iletiyi asistana yapıştırın ve yalnızca o satırı düzeltmesini isteyin.
- İstem sayılarla (dizi dereceleriyle) yazar. Sonucu nota adlarıyla okumak veya düzenlemek için düzenleyiciyi **cde** görünümüne geçirin (`c d e f g a h`; `h`, B yani natürel si demektir). Müzik aynı kalır.
- Tam başvuru kaynağı [TonalScript dil bilgisidir](../grammar/GRAMMAR.tr.md).

---

Bu istem [MIT lisansıyla](../LICENSE) yayımlanır. Bir asistanda kullanmak için kaynak göstermeniz gerekmez. Bir kopyasını veya uyarlamasını yayımlarsanız telif hakkı bildirimini ve lisans metnini koruyun.
