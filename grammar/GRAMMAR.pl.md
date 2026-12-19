# Gramatyka TonalScript

TonalScript zapisuje muzykę jako zwykły tekst: melodię, rytm, harmonię, teksty, wykresy akordów, gitarę TAB i perkusję. Plik TonalScript można odczytać w dowolnym edytorze tekstu, można go zapisać ręcznie lub za pomocą asystenta AI i otwiera się w [edytor TonalScript](https://app.tonalscript.com) jako zapis i dźwięk.

Ten przewodnik opisuje **gramatykę 1.0** zaimplementowaną w TonalScript 0.20 (grudzień 2026). Wszystkie kompletne przykłady w blokach `tonalscript` sprawdzono w silniku TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Spis treści: [Dokument](#1-document) · [Wysokość dźwięku](#2-pitch) · [Rytm](#3-rhythm) · [Akordy i harmonia](#4-chords-and-harmony) · [Pięciolinie i warstwy](#5-staves-and-layers) · [Słowa piosenki, symbole akordów i tekst w nutach](#6-lyrics-chord-charts-and-score-text) · [Forma i powtórzenia](#7-form-and-repeats) · [Znaki oktawowe](#8-octave-signs) · [Artykulacja i ekspresja](#9-articulation-and-expression) · [Zestaw perkusyjny i instrumenty perkusyjne](#10-drums-and-percussion) · [Tabulatura gitarowa](#11-guitar-tab) · [Opcje dokumentu](#12-document-options) · [Zapis wprowadzany i wyświetlany](#13-typed-and-displayed-forms) · [Wycofane zapisy](#14-retired-spellings) · [Pisanie poprawnego skryptu](#15-writing-a-correct-script)

<a id="1-document"></a>

## 1. Dokument

Dokument to ciąg linii. Tagi są pisane w nawiasach ostrych: `<tempo=84>`, `<s>`, `<ly>`.

| Linia | Znaczenie |
| --- | --- |
| `# Title` | Tytuł. `## Subtitle`, `### Composer`, `#### Lyricist`, `##### Arranger` i `###### Copyright` działają w ten sam sposób: wpisz samą nazwę, jeden poziom w każdej linii. Liczy się pierwsza linia każdego poziomu. |
| `<tempo=84> <4/4> <1=C>` | Ustawienia: tempo ćwierćnutowe, metrum i tonacja. |
| `<m1>` | Rozpoczyna się pomiar 1 i nowy system pięciolinii muzycznych. `<m2>`, `<m3>` … rozpocznij późniejsze pomiary. |
| `<s> 1 2 3 5 \|` | Linia muzyczna: znacznik pięciolinii muzycznej, a następnie nuty. |
| jakikolwiek inny ciąg słów | Zwykły tekst. Nigdy nie jest odtwarzany i nie pojawia się w partyturze. |

Linia nut bez znacznika stanowi kontynuację zapisanej nad nią pięciolinii (piętro 1, jeśli jej nie ma), nawet po pustej linii. Rozpocznij każdą linijkę muzyczną znacznikiem pięciolinii muzycznej i prowadź notatki poza akapitami prozatorskimi.

### Ustawienia

- Tempo `<tempo=84>`: ćwierćnuty na minutę, 30–240. Słowa tempa mogą występować przed numerem lub samodzielnie: `<tempo=Allegro 120>` drukuje pogrubione *Allegro* z ♩ = 120, a `<tempo=Andante mosso>` drukuje słowa i utrzymuje już działające tempo (60 po otwarciu utworu). Słowa zaczynają się od litery; ostateczna liczba to zawsze tempo, więc napisz „Tempo I”, a nie „Tempo 1”.
- Sygnatura czasowa  `<3/4>`, `<6/8>`: licznik 1–16, mianownik 2, 4, 8 lub 16.
- Tonacja  `<1=C>`, `<1=F#>`, `<1=Bb>` ; koniec tonacji molowej w `m`: `<1=Am>`, `<1=C#m>`.

Ustawienie umieszczone po znaczniku taktu zmienia się od tego taktu dla wszystkich pięciolinii: `<m5><tempo=90><3/4><1=G>`. Po pustej linii i z rzędem pięciolinii muzycznej tuż pod nią, taka linia również rozpoczyna fragment w tym takcie, jak naga linia `<m5>`: głos lub wiersz tekstu zapisany tam po raz pierwszy, np. `<s.2>`, zaczyna się w takcie 5. Pomiędzy rzędami jednego przejścia zmienia jedynie ustawienie.

### Przedtakt

`<m0>` to miara odbytu z jej rzeczywistą długością. `<m1>` podąża za nim.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

<a id="2-pitch"></a>

## 2. Wysokość dźwięku

### Stopnie skali danej tonacji

`1` – `7` to stopnie skali durowej na nucie tonicznej tonacji muzycznej, `0` to reszta. W C `1` to C4 (środkowy C).

| Napisz | Znaczenie |
| --- | --- |
| `1 2 3 4 5 6 7` | W C: C D E F G A B |
| `19` / `18` | Jedna oktawa w górę/w dół. `199` jest o dwie oktawy wyżej. Znaki przeciwne anulują: `198` = `1`. |
| `4#` / `7b` | Półton w górę/w dół. Dozwolone są `##` i `bb`. |
| `0` | Odpocznij |

Ta sama liczba oznacza tę samą wysokość muzyczną, gdziekolwiek się pojawi: w melodii, jako górna nuta akordu lub jako jego bas.

W tonacjach molowych liczby nadal oznaczają stopnie gamy durowej o tej samej tonice. Mol naturalny zapisz jako `1 2 3b 4 5 6b 7b`. W a-moll `3` oznacza C♯, a `3b` oznacza C. Żaden stopień nie jest automatycznie obniżany.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Litery: nazwy nut

Edytor może wyświetlać i edytować tę samą muzykę z nazwami nut zamiast numerów (widok cde ). Litery to `c d e f g a h`; `h` to B, a `hb` to B♭, podobnie jak w Niemczech i większości krajów Europy. Nagie litery podążają za sygnaturą muzyczną: w A-dur `a h c d e f g` to A B C♯ D E F♯ G♯. Napisz `♮` dla naturalnego, `#` i `b` dla absolutnie ostrego lub płaskiego. Znaki oktaw `9` / `8` i wszystkie znaczniki rytmu działają jak z liczbami.

Liczby są przechowywaną formą pliku TonalScript; redaktor dokonuje tłumaczenia pomiędzy dwoma widokami, a przełączanie nigdy nie zmienia muzyki. Wybierz to, co łatwiej ci będzie odczytać na ekranie, ale zapisz pliki, a AI odpowie cyframi: zwykły plik tekstowy zapisany literami nie zostanie odtworzony (nagi `d` odczytałby nawet jako akord d). Progi literowe TAB, takie jak `{-dcaba}`, są wyjątkiem i czytają to samo w pliku.

<a id="3-rhythm"></a>

## 3. Rytm

Nuta bez oznaczenia długości jest ćwierćnutą. Znaki wartości rytmicznej wpisuj po wysokości dźwięku.

| Napisz | Znaczenie |
| --- | --- |
| `1` | Ćwierćnuta |
| `1_` `1__` `1___` | Ósmy, szesnasty, 32. Każdy `_` zmniejsza wartość o połowę. |
| `1'` | Kropkowane: `1'` to kropkowana ćwiartka, `1_'` to kropkowana ósemka. |
| `1-` `1--` `1---` | Każdy `-` dodaje ćwiartkę: połowę, połowę z kropkami, całość. |
| `1_ 1_~` | Łuk przedłużający: Znak `~` umieść przy drugiej nucie o tej samej wysokości. |
| `(1_2_3_)` | Triplet: trzy równe nuty w czasie dwóch. |
| `0` `0_` `0-` | Reszta otrzymuje te same oceny. |
| `\|` | linie pomiarowe. `\|\|` to podwójne rozwiązanie. |

Krótkie notatki pisane razem mają wspólny mianownik: `1_2_3_4_`. Pomieszczenie rozpoczyna nową grupę belek: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Akordy i harmonia

### Notatki razem

Nuty w nawiasach brzmią razem, zapisane od góry do dołu lub w dowolnej kolejności: `[531]` to G E C w C. Po nawiasie umieszczane są znaki rytmiczne: `[531]-` to półnuta.

### Symbole akordów na pięciolinii muzycznej

Wielka litera po `[` to symbol akordu brzmiącego: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Użyj międzynarodowych korzeni (B to B naturalny, Bb to B♭). Małe litery w nawiasach oznaczają dosłowne uwagi tylko w widoku cde edytora; w pliku zapisz je jako liczby ( `[531]` ). Akord durowy A z dodaną sekstą jest zapisywany jako septyma mała na tym samym basie, `[Am7/C]`, a nie `[C6]`. Akceptowane są popularne pisownie, takie jak `CM7`, `C^7`, `Cmin7`, `Cø7` i `C°7`.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funkcje harmoniczne

Funkcja nazywa akord na podstawie jego roli w tonacji. Wielkie litery to główne, małe – mniejsze.

| Napisz | W C major |
| --- | --- |
| `T` `S` `D` | Tonik C, subdominant F, dominujący G (główny) |
| `t` `s` `d` | C drobne, F drobne, G drobne |
| `DD` / `SS` | Dominanta dominującej (główna D) / subdominanta subdominanty (główna B♭) |
| `Tp` `Sp` `Dp` | Względne akordy molowe: A moll, D moll, E moll |
| `TP` | Główny A |
| `Tg` `Dg` | Akordy przeciwne: E moll, B moll |
| `N` / `n` | Półton w górę: D♭-dur / D♭-moll |
| `Dv` | Zmniejszone: B D F |
| `Dvv` | Zmniejszone siódme: B D F A♭. `DV` to ten sam akord. |

Jak każda litera po pierwszej porusza akord:

| List | Od akordu durowego | Z akordu molowego |
| --- | --- | --- |
| `p` / `P` | Obniża prymę o tercję małą | Podwyższa prymę o tercję małą |
| `g` / `G` | Podwyższa prymę o tercję wielką | Obniża prymę o tercję wielką |
| `N` / `n` | Podwyższa prymę o półton | Podwyższa prymę o półton |
| `v` | Podwyższa prymę o tercję wielką i tworzy akord zmniejszony | Zachowuje prymę i tworzy akord zmniejszony |
| `v` po `v` | dodaje zmniejszoną septymę |  |

Wielka litera oznacza akord durowy, mała akord molowy. Zasady:

- Ścieżka ma maksymalnie trzy litery, nie licząc `v`.
- Tylko `DD` i `SS` powtarzają literę. Kolejny `T`, `S` lub `D` rozpoczyna nowy akord: `TSD` to trzy akordy, `T S D`.
- Litery relacji nie powtarzają się: `Tpp` nie jest akordem.
- Rytm następuje po ścieżce: `T_` to akord ósemkowy, `T_S_D_` to trzy akordy ósemkowe.

Kolor i siódemki , zapisane po ścieżce:

| Napisz | Akord na C |
| --- | --- |
| `T'` / `T"` | Akord septymowy C E G B♭ ( C7 ) / septyma wielka C E G B ( Cmaj7 ) |
| `T~` | Zawieszony czwarty C F G |
| `T9` | Zawieszony drugi C D G |
| `T99` | Rozszerzony C E G♯ |
| `T8` / `T88` | Porzuć brzmienie 2 / porzuć brzmienie 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Sopran – Funkcja – Bas ( SFB )

Liczba przed funkcją to nuta górna  ; akord jest zbudowany pod nim. Liczba po funkcji to bas  . Figura na końcu wybiera inwersję zamiast pisać bas.

| Napisz | Wynik w C |
| --- | --- |
| `5T` | C główny z G na górze: G E C |
| `19T` | C5 na górze: C5 G4 E4 |
| `5T1.` | G na górze, C4 napisane na basie |
| `19T18.` | C5 G4 E4 ponad C3 |
| `T.` `T,` `T:` `T;` | Bas na prymy, trzeci, piąty, siódmy |
| `T/` `T\` | Bas na drugim, czwartym |

Figura umieszcza swój bas w rejestrze najbliższym poniżej akordu. Akord ma co najwyżej cztery brzmiące nuty.

Całość uzupełnia górna nuta poza zwykłą triadą: `4T` to zawieszona kwarta ( C F G ), `7T` dodaje septymę wielką, `6T` gra akord na 6 ( A moll, napisany `6Tp` ), a `2T` utrzymuje tercję jako dodaną dziewiątkę ( C E G D). Wyraźne oceny wygrywają: `2T9` to zawieszona sekunda.

Harmonia trwa tak długo, jak pierwsza nuta górna, w przeciwnym razie pierwsza nuta basowa, w przeciwnym razie rytm własny funkcji (domyślnie ćwierćnuta).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Pięciolinie i warstwy

| Oznacz | kadra muzyczna |
| --- | --- |
| `<1>` `<2>` `<3>` | Ogólne pięciolinie muzyczne, klucz wiolinowy, w kolejności numerycznej |
| `<s>` `<a>` `<t>` `<b>` | Sopran, alt, tenor (treble 8vb), bas |
| `<p>`, następnie `<rh>` i `<lh>` | Pianino muzyczne z prawą i lewą ręką |
| `<g>` | Personel muzyczny do gitary z TAB |
| `<d>` / `<r>` | Zestaw perkusyjny / perkusja jednoliniowa |

Liczba znajdująca się po literze oznacza inną pięciolinię tego rodzaju (`<s2>`, `<rh2>`). Kropka dodaje niezależną warstwę (głos) na tej samej pięciolinii muzycznej: `<s.2>`, `<rh.2>`. Tagi instrumentów w swojej własnej linii wybierają brzmienie: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` i inne.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Kontynuuj warstwy

Warstwa może czerpać bas z innej warstwy: wpisz `bass=` i nazwę warstwy w znaczniku warstwy. Każda funkcja napisana bez nuty górnej, basu lub cyfry staje następnie nad nutą brzmiącą w tej warstwie basu, gdy się rozpoczyna, a ta nuta basowa wybiera inwersję (prymy, tercji, kwinty lub septymi; każda inna nuta utrzymuje pozycję prymy). Warstwa gra trzy głosy wyższe w pozycji zbliżonej od F3 w górę; sama warstwa basowa gra bas.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2 bass=lh> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Tutaj drugi `T` znajduje się nad E3 i staje się `T,`. `D` nad siódmym (F pod G) odczytuje V⁴₂. Funkcje z zapisanymi liczbami lub cyfrą zachowują je dokładnie. Napisz raz `bass=`; późniejsze linie mogą używać zwykłego `<rh.2>`. Inteligentne brzmienie (`<voicing=full>`) nadal wybiera spośród głosów tego basu. W przypadku Smart Voicing i `<doubling=omit>` głosy wyższe nie powtarzają klasy wysokości nuty basowej, więc nigdy nie poruszają się w oktawach z basem: triada zachowuje swoje dwa pozostałe tony (nad basem głównym, tercją i piątą). Następnie `<fifth=omit>` opuszcza kwintę tylko tam, gdzie pozostają dwa górne tony, jak w akordzie septymowym (trzecim i septymowym).

Etykiety akordów kierują się wszędzie tą samą zasadą: kiedy bas innej pięciolinii jest septymą zapisanego akordu, analiza wskazuje na akord septymowy. Dzieje się tak również wtedy, gdy inteligentne brzmienie pomija kwintę akordu.

### Najlepsze warstwy i parowanie dłoni fortepianu

Górna warstwa jest lustrem warstwy ciągłej: wpisz `top=` i nazwę warstwy. Każda funkcja napisana bez własnej górnej nuty znajduje się następnie pod nutą brzmiącą w tej warstwie w momencie jej uruchomienia. Nazwana warstwa odtwarza tę górną nutę; górna warstwa gra akord, który ręka może dosięgnąć pod nią: bas w zakresie basu (około E2 – D3 ) i dwie wewnętrzne nuty blisko basu, wszystkie poniżej najwyższej nuty. Funkcja bez cyfry znajduje się w pozycji pierwiastkowej; cyfry i zapisane numery basowe nadal wybierają bas. Nuta górna, która nie jest dźwiękiem akordu (nuta przelotna), jedynie ustawia rejestr. W miejscu, w którym znajduje się nazwana warstwa, akord pozostaje niski i odtwarza każdy dźwięk akordu. Warstwa przyjmuje `bass=` lub `top=`.

W pięciolinii fortepianu (`<p>`) pary dwóch rąk nie mają żadnego atrybutu. Sama funkcja w `<lh>` stoi pod nutą prawej ręki dokładnie tak, jak w `top=`, a sama funkcja w `<rh>` stoi nad nutą lewej ręki dokładnie tak, jak w `bass=`. Warstwy łączą się w pary według numerów (`<rh.2>` z `<lh.2>`). Tam, gdzie obie ręce piszą funkcje, nic nie łączy się w pary. Zapisane górne nuty, zapisane basy i akordy nawiasowe pozostają dokładnie takie, jakie zostały zapisane. Wpisz `top=` lub `bass=` dla innej warstwy lub dla partii organów, klawesynu i chóru, które nigdy nie łączą się automatycznie.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Tutaj lewa ręka gra G2 D3 G3 pod B4, C3 E3 G3 pod A4, D3 F♯3 A3 pod G4 i G2 D3 B3 pod F♯4, co jest nutą przelotną: akord pozostaje zwykłą toniką.

Każda pięciolinia muzyczna ma swoją własną oś czasu. Zmierz znaczniki linii muzycznej w górę: napisz `<m2>` przed drugim taktem każdej pięciolinii muzycznej lub umieść samodzielną linię `<m2>` przed pięcioliniami tego systemu.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Słowa piosenki, symbole akordów i tekst w nutach

Wiersze danych podążają za pięciolinią muzyczną, do której należą. Cel po `:` wyraźnie wymienia personel muzyczny.

| Rząd | Znaczenie |
| --- | --- |
| `<ly> …` | Tekst, jedna sylaba na nutę. `<ly:s>` celuje w sopran, `<ly2:s>` to zwrotka 2. `<ly^:s>` drukuje wiersz nad pięciolinią muzyczną. |
| `<ch> …` | Symbole akordów pokazane nad pięciolinią muzyczną. Cichy. |
| `<fn> …` | Funkcje pokazane cyframi rzymskimi poniżej dolnej pięciolinii muzycznej. Cichy. |
| `<tx> … </tx>` | Tekst partytury w jednej linii. |
| `<pd> …` | Przytrzymaj pedał (fortepian) lub pozwól dzwonić (gitara), jeden znak na nutę. Ciche dane. |
| `<tb:g1> …` | Gitara TAB dla personelu muzycznego `g1` (sekcja 11 ). |

Tekst piosenki . Oddziel sylaby spacjami i zachowaj linie taktu muzyki. Łącznik końcowy łączy słowo ( `Morn- ing` ), `_` rozciąga poprzednią sylabę na następną nutę, a `*` pomija nutę. `^` po zwrotce ( `<ly^:s>`, `<ly2^:s.2>` ) drukuje ten wiersz nad pięciolinią muzyczną, jak w przypadku solówki, która dzieli pięciolinię z chórem.

Wykresy akordów . Tylko w takcie akordów, akordy dzielą takt równomiernie: w 4/4 `[C] [G]` stawia G na takcie 3. Przy zatrzymaniu, pauzie lub znaku rytmu w takcie akordy używają rytmu nutowego: nieoznaczony akord to ćwierćnuta, każdy `-` trzyma go o ćwierć dłużej, a `0` to pauza ćwierćnutowa, więc `[C] - - [G]` ustawia G na takt 4. `·` ukrywa akord w swoim rytmie. Wiersz `<ch>` to tylko etykieta; aby usłyszeć akordy, zapisz je na pięciolinii muzycznej.

Funkcje na wykresie. `<fn> T | D' T |` etykiety I, V⁷, I w C. W wierszu `<fn>` `D` oznacza dominującą; w rzędzie `<ch>` `D` jest akordem durowym D. Wiersz `<fn>` zachowuje ten sam rytm co rząd akordów: `<fn> T - - D |` stawia I na takt 1 i V na takt 4, a `T_` lub `D__` skraca funkcję jak na pięciolinii muzycznej. Nawiasy w rzędzie `<fn>` to dosłowne symbole akordów; napisz puste funkcje.

Tekst partytury . `<tx> rit. </tx>` w osobnej linii przechodzi do pierwszego taktu linii muzycznej powyżej; `<tx> <m5> a tempo </tx>` nazywa miarę. Wewnątrz linii muzycznej oznacza ten rytm. Wpisy zespołów, takie jak „Tutti”, „Solo”, „S solo” lub „Chor”, są drukowane pogrubioną czcionką, a wskazówki dotyczące wykonania, takie jak „cresc.”, „dim.”, „rit.”, „poco a poco cresc”. lub „(cresc.)” kursywą.

Pedał . Rząd `<pd>` zawiera jeden znacznik na każdy atak nutowy: `P` wciska pedał podtrzymania przy tej nucie (zapisany ponownie, gdy jest wciśnięty, zmienia pedał), `*` zwalnia go po tej nucie, a `-` pozostawia go bez zmian. `|` może oddzielać środki. Na fortepianie obie ręce dzielą pedał i drukuje się jako Ped. nawiasy; na pięciolinii gitarowej w tym samym rzędzie rozbrzmiewają nuty. Odtwarzanie, eksport MIDI i MIDI podążają za nim (CC64). Nigdy nie zmienia nut. Na organach, klawesynie i innych instrumentach klawiszowych bez pedału podtrzymania rząd jest zachowany, ale ukryty i cichy.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

Wiersze wieloliniowe. Rząd tekstu, akordu lub pedału zamknięty własnym znacznikiem i ukośnikiem może zawijać się w kilku wierszach i czytać jako jeden wiersz: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. znaczniki personelu muzycznego nigdy się nie zamykają. Wiersz TAB jest zawijany bez znacznika zamykającego: nieoznaczona linia znajdująca się bezpośrednio pod nim, rozpoczynająca się kształtem TAB, stanowi kontynuację tego samego wiersza (sekcja 11 ).

```tonalscript
<tempo=100> <4/4> <1=C>
<1> 1 2 3 4 | 5 6 7 19 |
<ly:1> Bright stars
shine on | ev- er bright and | </ly:1>
<ch> [C] - - [G] | [F] [C] |
<tx> <m2> rit. </tx>
```

<a id="7-form-and-repeats"></a>

## 7. Forma i powtórzenia

| Napisz | Znaczenie |
| --- | --- |
| `\|: … :\|` | Powtórz raz (dwa przejścia) |
| `:\|*3` | W sumie trzy przebiegi (2–16) |
| `\|>` … `:\|` | Pierwsze zakończenie. Drugie zakończenie następuje po znaku powtórzenia; `>\|` zamyka dłuższe drugie zakończenie, `>\|\|` z zamkniętym wspornikiem. |
| `%` | Powtórz poprzedni środek, sam w swojej mierze |
| `\|\|` | Podwójna miara |
| `<m8><d.c. al fine>` | Skoki na miarę: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Sekcja A z miary 1. `@[>ABBA]` ustala kolejność odtwarzania. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

Nuta remisowa ( `~` ) na pierwszej nucie drugiego zakończenia stanowi kontynuację nuty zapisanej przed pierwszym zakończeniem, a nie ostatnią nutę pierwszego zakończenia. Tutaj na obu zakończeniach znajduje się C drugiego taktu:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Znaki oktawowe

`<+8>` odtwarza następującą muzykę tej pięciolinii muzycznej o oktawę wyżej i pobiera 8va; `<-8>` oktawę niżej z 8vb. `<+0>` powraca do normalnego rejestru. Znaki zastępują się nawzajem i nigdy nie kumulują się; nie mają znacznika zamykającego.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Artykulacja i ekspresja

Łuk frazowy obejmuje dwie lub więcej nut w pojedynczych gwiazdkach. Co drugi znak to przedrostek nawiasu klamrowego zapisany bezpośrednio przed nutą, akordem lub funkcją, którą oznacza. Stos prefiksów: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Napisz | Znaczenie |
| --- | --- |
| `*1_2_ 3*` | frazesowanie |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, akcent, marcato, fermata |
| `{ppp}` … `{fff}` | Dynamika: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dynamika redakcyjna: odtwarza jak zwykły i drukuje w nawiasach |
| `3 {br}4` | Znak oddechu po 3: zapisz go przed nutą następującą po oddechu |
| `3 {cs}4` | Caesura po 3, napisana w ten sam sposób |
| `{ap}[531]` | Akord arpeggiowy |
| `{2}1` `{32}1` | Notatki Grace przed notatką |
| `{tr}3` | Tryl z górnym sąsiadem skali; `{tr#}` / `{trb}` zmień to |
| `{mo}` / `{mo/}` | Górny/dolny mordent |
| `{tm}` `{tm/}` `{tm//}` | Tremolo w 32., ósemce, szesnastce |
| `{tn}5` / `{tn/}5` | Zakręt / zakręt odwrócony; `{tn#}` / `{tnb}` zmieniają górnego sąsiada |
| `{cr}1` … `{/cr}4` | Spinka do włosów Crescendo; `{/cr}` zamyka go przed nutą, w której się kończy |
| `{dim}1` … `{/dim}4` | Spinka do włosów Diminuendo, zamykana w ten sam sposób |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Dynamika akcentu na jednej nucie; `{fp}` kontynuuje grę na fortepianie |
| `{fe}0` `{f}0` | Fermata czyli dynamika na pauzie |
| `{ca}4` / `{(ca)}4` | Dzięki uprzejmości przypadkowe, zwykłe lub w nawiasach; dźwięk pozostaje niezmieniony |
| `{f0}` … `{f5}` | Numer palca (ciąg otwarty 0 =); na akordzie po jednej cyfrze na nutę od dołu: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Numer ciągu w kółku; `{f2}{s3}5` łączy w sobie jedno i drugie |
| `·` `·_` `·'` | Niewidoczna reszta: przechowuje czas warstwy i nic nie drukuje |

Akcenty grają głośniej, a nuty staccato są o połowę krótsze. Spinka do włosów kończy się również przed następną dynamiką lub spinką do włosów w jej części. Dynamika brzmi własnym głosem; głos pozbawiony własnej dynamiki podąża śladami innych głosów na pięciolinii muzycznej. `<groove=swing>` lub `<groove=inegal>` zmieniają wydajność, a nie notację. Swing opóźnia każdą nutę rozpoczynającą się od ósemki poza rytmem, także po nucie z kropką, remisie lub pauzie.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

Seria . Zamknięcie po ostatniej nucie zamienia `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` lub `{fe}` w zakres od każdej nuty aż do bliższej: `{st}1 2 3 4{/st}`. Przedrostek bez własnego zamknięcia nadal oznacza jedną nutę. Zakresy mogą krzyżować się z miarami i układać się w stosy: `{st}{ac}1 2{/ac} 3{/st}`. Dynamika nie ma formy zakresu, ponieważ dynamika trwa do następnej.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

Nuty są odtwarzane, ale nie śpiewane, jak na przykład wprowadzenie zapisane na pięciolinii wokalnej. `{cu}`… `{/cu}` drukuje je w normalnym rozmiarze, a `{cu-}`… `{/cu-}` w małym. Grają na pianinie, Chimera nigdy ich nie śpiewa, a wiersze z tekstami je pomijają, więc teksty nie potrzebują dla nich `*`. Tam, gdzie nuty nakładają się na nuty śpiewane, zapisz je na innej warstwie (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` i `{cs}` należą do poprzedniej nuty pięciolinii muzycznej i potrzebują nuty po nich; nie zmieniają terminu. Fragment chóru ze słowami w tempie, dynamiką redakcyjną, oddechem, cezurą i tekstem nad pięciolinią muzyczną:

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

## 10. Zestaw perkusyjny i instrumenty perkusyjne

`<d>` to zestaw perkusyjny, `<r>` to jednoliniowa pięcioliniowa pięciolinia muzyczna. Każdy instrument jest literą; numery 1–9 wpisz te same litery.

| tonacja | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| List | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Dźwięk | kopnięcie | sidła | zamknięty hi-hat | niski tom | środkowy tom | wysoki tom | awaria | jeździć | otwarty hi-hat |

Wielkie litery dodają akcent ( `S` ). `[kx]` uderza razem, `(k_s_x_)` to trójka, `{s}s` to gracja, `{tm}s` to roll, a `0` to odpoczynek. `·` wycisza rytm bez przerwy. W `<r>` `t` jest tamburynem. `<ly:d>` zapisuje przyklejanie takie jak `R L R L`. Inne uderzenia: werbel duchowy `sb`, cross-stick `s#`, akustyczny bęben basowy `k̶`, hi-hat pedałowy `x̶` i dzwonek `r̸`.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tabulatura gitarowa

Rząd TAB zawiera dokładne struny i progi. Kształt w nawiasach zawiera listę ciągów od najniższego (ciąg 6 ) do najwyższego (ciąg 1 ); `-` pozostawia ciszę, `x` jest wyciszonym atakiem. Progi 0–11 to `0123456789AB`; kropka powyżej dodaje 12. Czas trwania jest zgodny z nawiasami klamrowymi.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` i `<capo=2>` ustawiają instrument przed TAB. W widoku cde te same progi są zapisane literami ( `{-dcaba}` ). Pełna gramatyka TAB, łącznie z lutniami i sparowanymi kursami, znajduje się w odnośniku TAB redaktora.

Wiersz TAB może się zawijać: linia znajdująca się bezpośrednio pod nim, rozpoczynająca się od kształtu, stanowi kontynuację wiersza bez nowego znacznika. Krótki nawias klamrowy, taki jak `{ff}` lub `{2}` na początku wiersza, jest przedrostkiem wyrażenia lub wdzięku, a nie kształtu.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Dwie kropki powyżej dodają 24. Liczba przed kształtem przypinająca notatkę do tych ciągów: `<tb:g1> 1{----1-} 3{----5-} |`.

Na pięciolinii gitarowej numery palców i strun (sekcja 9) prowadzą automatyczne TAB: `{f0}` pyta o strunę otwartą, `{f1}` – `{f4}` o nutę progową, a `{sN}` o strunę N. Zapisane pozycje TAB nie są przesuwane.

<a id="12-document-options"></a>

## 12. Opcje dokumentu

| Oznacz | Efekt |
| --- | --- |
| `<voicing=full>` | Inteligentne brzmienie: funkcje wybierają płynny głos prowadzący całą frazę. Zapisane nuty górne i basowe pozostają stałe. |
| `<voicing=off>` | Domyślnie: każda funkcja wykorzystuje swoje bliskie brzmienie pod górną nutą. |
| `<fifth=omit>` / `<fifth=keep>` | Inteligentne brzmienie może obniżyć idealną piątą część/utrzymać ją |
| `<doubling=omit>` / `<doubling=allow>` | Zabrania się powtarzania zajęć muzycznych w głosach wewnętrznych/dubletach |
| `<third=omit>` | Brzmienie akordu mocy |
| `<temperament=just>` | Strojenie odtwarzania: `equal` (domyślnie), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | A4 w Hz, 380–480 (domyślnie 440) |

Bez tych znaczników tonowych pełne brzmienie zachowuje pełne akordy. Po napisaniu jednego z nich napisz zarówno `fifth`, jak i `doubling`, aby wynik był jednoznaczny.

<a id="13-typed-and-displayed-forms"></a>

## 13. Zapis wprowadzany i wyświetlany

Edytor pokazuje niektóre znaki jako symbole łączące. Obie pisownie oznaczają to samo, a pliki mogą używać obu.

| Wpisane | Wyświetlane |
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

Przypadek jest zapisywany jako skok łączący w przypadkowej pozycji, niezależnie od kolejności, w jakiej został wpisany: `4#9`, `49#` i `4̇#` stają się `4̸̇` ; `3b9` staje się `3̶̇`. Aby przeszukać zapisany plik pod kątem ostrych lub płaskich elementów, wyszukaj skok (U+ 0338 ostry, U+ 0336 płaski). Tekst wklejony w złożonej formie Unicode, np. `ḃ` lub `ḅ`, jest odczytywany jako `b` z łączącą kropką oktawową.

<a id="14-retired-spellings"></a>

## 14. Wycofane zapisy

Te starsze formy nie są gramatyką; nie pisz ich. Edytor konwertuje je jednorazowo, gdy otwiera się stary plik.

| Stary | Aktualny |
| --- | --- |
| `<title="…">`, `<composer="…">` | `# Title`, `### Composer` |
| `<tab> … </tab>` | `<tb:g1> …` |
| `<C:s1>`, `<L>`, `<s1-ly>` | `<ch:s1>`, `<ly>`, `<ly:s1>` |
| `</+8>`, `</-8>` | `<+0>` |
| `**…**`, `***…***` | `{ac}`, `{st}` przed każdą nutą (stare serie gwiazdek są usuwane wraz z powiadomieniem) |
| `:\|x3`, `:\|×3` | `:\|*3` (stara forma nadal jest odtwarzana, ale nie została przepisana) |
| Linie komentarza `#` | zwykłe linie tekstu |

<a id="15-writing-a-correct-script"></a>

## 15. Pisanie poprawnego skryptu

W tej sekcji zebrano najczęściej popełniane błędy przez ludzi i asystentów AI, wraz z regułą, która pozwala uniknąć każdego z nich.

### W której oktawie znajduje się liczba

Zwykłe liczby `1` – `7` leżą w jednej oktawie: rozpoczynają się od nuty tonicznej tonacji muzycznej na poziomie lub powyżej środkowego C ( C4 ) i pozostają poniżej C5. `8` i `9` po liczbie przesuwają ją w dół lub w górę o oktawę; nigdy nie są to stopnie skali.

| tonacja | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C | C4 | G4 | B4 | C3 | G3 | C2 |
| G | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F | F4 | C5 | E5 | F3 | C4 | F2 |
| A drobne (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Żaden personel muzyczny nie zmienia rejestru za Ciebie: `1` na `<b>` lub `<lh>` ma tę samą wysokość muzyczną, co `1` na `<s>`. Zapisz bas i lewą rękę za pomocą `8` lub `88`. Typowe zakresy tonalne - numery C: sopran `1` – `59` ( C4 – G5 ), alt `58` – `29` ( G3 – D5 ), tenor `18` – `5` ( C3 – G4), bas `388` – `1` (E2 – C4); fortepian lewa ręka o `188` – `1` ( C2 – C4 ). Symbole akordów zapisane na pięciolinii muzycznej (`[C]`, `[Am]`) brzmią wokół środkowego C na każdej pięciolinii, więc zamiast tego lewa ręka lub bas są zapisywane cyframi.

### Liczenie miary

Policz każdy takt w ćwierćnutach. Musi być równy metrum: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Tylko odbyt `<m0>` jest krótszy.

| zmierzyć w 4/4 | Policz |  |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | poprawne |
| `3- 2 1-` | 2 + 1 + 2 = 5 | o jedno uderzenie za dużo |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | poprawne |

W 6/8 rytm to ćwiartka z kropką: `1' 2'`, `1_2_3_ 4_5_6_` i `1--` to miary pełne.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Teksty, które pasują

W każdym takcie sylaby plus `_` i `*` muszą być równe nutom tego taktu; pauzy, a druga nuta nuty nie ma sylaby. Zachowaj linie taktu muzyki w rzędzie lirycznym. Koreański, japoński i chiński przyjmują po jednym znaku na nutę, oddzielonymi spacjami.

### Zakończenia

`|>` wyznacza jedynie początek pierwszego zakończenia, które zamyka się `:|`. Drugie zakończenie zaczyna się zaraz po tym znaku powtórzenia i nie ma znaku otwierającego: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Tylko drugie zakończenie dłuższe niż jeden takt wymaga `>|` (lub `>||` ) na swoim końcu. Nuta powiązana z drugim zakończeniem (`~` na pierwszej nucie) stanowi kontynuację nuty poprzedzającej `|>`.

### Gitara

Rząd TAB to cała partia gitary: drukuje zapis nutowy, a TAB i brzmi. Nie zapisuj ponownie tych samych akordów w linii pięciolinii muzycznej `<g>`, gdyż gitara zagra je dwukrotnie. W kształcie `-` to struna, na której się nie gra, a `x` to wyciszony, perkusyjny hit: otwarty akord D to `{--0232}`, a nie `{xx0232}`.

### Krótka lista kontrolna

1. Linia ustawień z tempem, metrum i tonacją; koniec tonacji molowej w `m`.
2. Każda linia muzyczna zaczyna się od znacznika muzycznej pięciolinii; `<p>`, `<guitar>` i `<drum>` są samodzielnymi produktami w swojej linii.
3. Każdy takt każdej pięciolinii muzycznej składa się na metrum, a wszystkie pięciolinie muzyczne systemu mają tę samą liczbę taktów.
4. Bas i lewa ręka używają `8` lub `88`; głosy zachowują swój porządek i zasięg.
5. W tonacji molowej `3b`, `6b` i `7b` dla molla naturalnego; `7` tylko dla tonu wiodącego.
6. Teksty pasują do notatek miarę po miary.
7. Nic z sekcji 14.

---

Gramatyka TonalScript © 2026 projekt TonalScript. Ten dokument jest objęty licencją [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Możesz go udostępniać i dostosowywać, także komercyjnie, z podaniem autorstwa. Nazwy „TonalScript” i „TonalPad” nie są przez nią licencjonowane.
