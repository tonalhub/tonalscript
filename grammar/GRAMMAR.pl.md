# Gramatyka TonalScript

[Oryginał w języku angielskim](GRAMMAR.md)

TonalScript zapisuje muzykę zwykłym tekstem: melodię, rytm, harmonię, słowa piosenki, rozpiski akordów, tabulaturę gitarową i perkusję. Plik TonalScript przeczytasz w każdym edytorze tekstu. Możesz go napisać ręcznie albo poprosić o to asystenta AI, a [edytor TonalScript](https://app.tonalscript.com/?lang=pl) pokaże go jako nuty i odtworzy.

To aktualna gramatyka, zgodna z TonalScript 0.25.19 (grudzień 2026), i jedyna obowiązująca: zapis, którego tu nie opisano, nie jest zapisem TonalScript. Każdy kompletny przykład w bloku `tonalscript` sprawdzono w silniku TonalScript.

```tonalscript
# Morning Light
### Your name
<tempo=84> <4/4> <1=C>
<m1>
<s> 1 2 3 5 | 6 5 4 3 |
<ly:s> Morn- ing light is | com- ing through the |
<ch:s> [C] | [Am] [F] |
```

Spis treści: [Dokument](#1-document) · [Wysokość dźwięku](#2-pitch) · [Rytm](#3-rhythm) · [Akordy i harmonia](#4-chords-and-harmony) · [Pięciolinie](#5-staves-and-layers) · [Słowa, akordy i tekst](#6-lyrics-chord-charts-and-score-text) · [Forma](#7-form-and-repeats) · [Znaki oktawowe](#8-octave-signs) · [Ekspresja](#9-articulation-and-expression) · [Perkusja](#10-drums-and-percussion) · [Tabulatura gitarowa](#11-guitar-tab) · [Opcje](#12-document-options) · [Formy wyświetlane](#13-typed-and-displayed-forms) · [Jak napisać poprawny skrypt](#14-writing-a-correct-script)

<a id="1-document"></a>

## 1. Dokument

Dokument składa się z kolejnych linii tekstu. Znaczniki zapisuje się w nawiasach ostrych: `<tempo=84>`, `<s>`, `<ly>`.

| Linia | Znaczenie |
| --- | --- |
| `# Title` | Tytuł. Tak samo działają `## Subtitle` (podtytuł), `### Composer` (kompozytor), `#### Lyricist` (autor słów), `##### Arranger` (aranżer) i `###### Copyright` (prawa autorskie): wpisz samą nazwę lub nazwisko, jeden poziom w linii. Liczy się pierwsza linia każdego poziomu. |
| `<tempo=84> <4/4> <1=C>` | Ustawienia: tempo w ćwierćnutach, metrum i tonacja. |
| `<m1>` | Rozpoczyna takt 1 i nowy system. `<m2>`, `<m3>` … rozpoczynają dalsze takty. |
| `<s> 1 2 3 5 \|` | Linia muzyki: znacznik pięciolinii, a po nim nuty. |
| każda inna linia złożona ze słów | Zwykły tekst. Nigdy nie jest odtwarzany i nie pojawia się w nutach. |

Linia nut bez znacznika jest dalszym ciągiem pięciolinii z linii bezpośrednio nad nią. Po pustej linii lub po linii słów jest zwykłym tekstem, podobnie jak nuty zapisane po znaczniku, który stoi sam, na przykład `<drum>`. Taka linia nie jest odtwarzana, a edytor wskazuje ją w powiadomieniu. Każdą linię muzyki zaczynaj od znacznika pięciolinii i nie wplataj nut w akapity zwykłego tekstu.

### Ustawienia

- **Tempo** `<tempo=84>`: liczba ćwierćnut na minutę, 30–240. Określenie słowne może stać przed liczbą albo samodzielnie: `<tempo=Allegro 120>` drukuje pogrubione *Allegro* i ♩ = 120, a `<tempo=Andante mosso>` drukuje same słowa i zachowuje dotychczasowe tempo (60, jeśli stoi na początku utworu). Określenie zaczyna się od litery, a liczba na końcu zawsze oznacza tempo, dlatego pisz „Tempo I”, a nie „Tempo 1”.
- **Metrum** `<3/4>`, `<6/8>`: licznik 1–16, mianownik 2, 4, 8 lub 16. `<4/4=C>` drukuje metrum 4/4 jako znak C, a `<2/2=C/>` drukuje alla breve jako ¢; znak zmienia tylko to, co widać w druku.
- **Tonacja** `<1=C>`, `<1=F#>`, `<1=Bb>`; tonacje molowe kończą się na `m`: `<1=Am>`, `<1=C#m>`.

Ustawienie wpisane za znacznikiem taktu obowiązuje od tego taktu we wszystkich pięcioliniach: `<m5><tempo=90><3/4><1=G>`. Jeśli przed taką linią jest pusta linia, a bezpośrednio pod nią wiersz pięciolinii, rozpoczyna ona także fragment od tego taktu, tak jak samo `<m5>`: głos lub wiersz słów, który pojawia się tam po raz pierwszy, na przykład `<s.2>`, zaczyna się w takcie 5. Między wierszami tego samego fragmentu taka linia zmienia tylko ustawienie.

### Przedtakt

`<m0>` to przedtakt o rzeczywistej długości. Po nim następuje `<m1>`. Wiersz perkusji zaczyna się od `<m1>` albo ma w miejscu przedtaktu pauzę tej samej długości, na przykład `<d> 0_ | x x x x |`. Uderzenia perkusji w przedtakcie nie są obsługiwane.

```tonalscript
<tempo=96> <3/4> <1=G>
<m0>
<1> 5 |
<m1>
<1> 1 2 3 | 5-- |
```

### Podział na strony

`<page>` rozpoczyna nową stronę od pierwszego taktu zapisanego po tym znaczniku. Wpisz go w osobnej linii nad znacznikiem `<mN>` danego taktu albo wewnątrz wiersza, przed taktem. Znacznik wpływa tylko na układ stron w „Widoku papieru”, w druku i w PDF: nuty, czas, numery taktów i odtwarzanie pozostają bez zmian. Nowa strona zawsze zaczyna też nowy system. `<page>` przed pierwszym taktem lub po ostatnim nie ma żadnego skutku.

```tonalscript
<tempo=80> <4/4> <1=C>
<m1>
<s> 1 2 3 4 | 5 6 7 19 |
<page>
<m3>
<s> 19 7 6 5 | 4 3 2 1 |
```

### Kilka utworów w jednym skrypcie

`# Title` zapisane pod muzyką rozpoczyna kolejny utwór, jeśli muzyka zaczyna się tam od nowa: linie pod tytułem ustalają metrum, tempo lub tonację albo pięciolinia, która ma już muzykę, pojawia się ponownie bez numeru taktu lub od wcześniejszego numeru.

```tonalscript
# First song
<tempo=80> <4/4> <1=C>
<s> 1 2 3 4 | 5 6 7 19 |

# Second song
### Composer
<m3><3/4> <1=G>
<s> 1 2 3 | 4 5 6 |
```

Utwór powyżej kończy się kreską końcową. Nowy utwór zaczyna się od nowego systemu, ma własne linie od `#` do `#####` i ponownie pokazuje tonację, metrum i tempo; linia praw autorskich `######` dotyczy całego skryptu. Aby zacząć nową stronę, wpisz `<page>` nad tytułem. `<mN>` wskazuje jeden takt całego skryptu, więc numeracja biegnie dalej: edytor wpisuje `<mN>` pod kolejnym tytułem i przenumerowuje ten utwór, gdy muzyka nad nim się wydłuża lub skraca, a w druku takty każdego utworu są liczone znów od 1. Tonacja, metrum i tempo obowiązują dalej, dopóki nowy utwór nie poda własnych. Powtórzenia, D.C. i D.S. oraz dynamika nigdy nie przechodzą do innego utworu. Wszystkie utwory korzystają z tych samych pięciolinii skryptu.

Linia zaczynająca się od `# ` jest zawsze tytułem lub nazwiskiem, nigdy komentarzem. Uwagi zapisuj jako zwykłe linie tekstu bez `#`.

<a id="2-pitch"></a>

## 2. Wysokość dźwięku

### Cyfry: stopnie tonacji

`1`–`7` to stopnie gamy durowej zbudowanej na tonice, a `0` to pauza. W C-dur `1` to C4 (c razkreślne). Nazwy dźwięków są w tym dokumencie międzynarodowe: B to polskie H, a Bb lub B♭ to polskie B.

| Zapis | Znaczenie |
| --- | --- |
| `1 2 3 4 5 6 7` | W C-dur: C D E F G A B |
| `19` / `18` | Oktawa w górę / w dół. `199` to dwie oktawy w górę. Każdy kolejny znak przesuwa o następną oktawę: `1888` to trzy oktawy w dół. Przeciwne znaki się znoszą: `198` = `1`. |
| `4#` / `7b` | Półton w górę / w dół. Można też pisać `##` i `bb`. |
| `0` | Pauza |

Ta sama cyfra oznacza tę samą wysokość wszędzie: w melodii, jako górny dźwięk akordu i jako jego bas.

**Tonacje molowe zapisuje się dosłownie.** Cyfry pozostają stopniami gamy durowej o tej samej tonice, dlatego gamę molową naturalną zapisuje się `1 2 3b 4 5 6b 7b`. W a-moll samo `3` to C♯, a `3b` to C. Nic nie jest obniżane automatycznie.

```tonalscript
<4/4> <1=Am>
<1> 1 2 3b 4 | 5 6b 7b 19 |
```

### Litery: nazwy dźwięków

Edytor może pokazać tę samą muzykę z nazwami dźwięków zamiast cyfr i tak też można ją edytować (widok **cde**). Małe litery wpisuje się według zapisu niemieckiego, `c d e f g a h`: `h` to międzynarodowe B, a `hb` to B♭. Symbole akordów pisane wielką literą pozostają międzynarodowe: `[B]` to H-dur, a `[Bb]` to B-dur. Litery bez znaku stosują się do znaków przykluczowych: w A-dur `a h c d e f g` to A B C♯ D E F♯ G♯. Kasownik zapisz jako `♮`, a krzyżyk i bemol niezależne od znaków przykluczowych jako `#` i `b`. Znaki oktawy `9`/`8` i wszystkie znaki rytmiczne działają tak samo jak przy cyfrach.

W pliku TonalScript muzyka jest zapisana cyframi. Edytor przelicza jeden widok na drugi, a przełączanie nigdy nie zmienia muzyki. Na ekranie wybierz to, co łatwiej ci się czyta, ale pliki i odpowiedzi AI zapisuj cyframi: plik tekstowy zapisany literami nie zagra (samo `d` zostałoby nawet odczytane jako akord d). Wyjątkiem są progi zapisane w tabulaturze literami, na przykład `{-dcaba}`: w pliku czyta się je tak samo.

<a id="3-rhythm"></a>

## 3. Rytm

Nuta bez oznaczenia jest ćwierćnutą. Znaki rytmiczne stoją po wysokości dźwięku.

| Zapis | Znaczenie |
| --- | --- |
| `1` | Ćwierćnuta |
| `1_` `1__` `1___` | Ósemka, szesnastka, trzydziestodwójka. Każdy `_` skraca wartość o połowę. |
| `1'` | Kropka: `1'` to ćwierćnuta z kropką, `1_'` to ósemka z kropką. |
| `1-` `1--` `1---` | Każdy `-` dodaje ćwierćnutę: półnuta, półnuta z kropką, cała nuta. |
| `1_ 1_~` | Łuk przedłużający: `~` stoi przy drugiej nucie, która powtarza tę samą wysokość. |
| `(1_2_3_)` | Triola: trzy równe nuty w czasie dwóch. |
| `(!1_2_3_)` | Ta sama triola, drukowana bez klamry i cyfry. `!` działa we wszystkich grupach nieregularnych. |
| `0` `0_` `0-` | Pauzy mają te same znaki. |
| `\|` | Kreska taktowa. `\|\|` to podwójna kreska taktowa. |

Krótkie nuty zapisane razem łączy wspólna belka: `1_2_3_4_`. Spacja zaczyna nową grupę: `1_2_ 3_4_`.

```tonalscript
<4/4> <1=C>
<1> 1 1_ 1_ 1__1__1_ 1 | 1' 1_ 1- | (1_2_3_) 3_ 3_~ 1- |
```

<a id="4-chords-and-harmony"></a>

## 4. Akordy i harmonia

### Dźwięki grane razem

Dźwięki w nawiasie kwadratowym brzmią jednocześnie. Można je zapisać od góry do dołu albo w dowolnej kolejności: `[531]` to w C-dur G E C. Znaki rytmiczne stoją za nawiasem: `[531]-` to półnuta.

### Symbole akordów na pięciolinii

Wielka litera po `[` to brzmiący symbol akordu: `[C] [Dm7] [G7] [Cmaj7] [F#m] [Bbmaj7] [C/E]`. Prymy zapisuj międzynarodowo (B to polskie H, Bb to B♭). Małe litery w nawiasie to zwykłe dźwięki, ale tylko w widoku cde edytora; w pliku zapisz je cyframi (`[531]`). Akord durowy z dodaną sekstą zapisuje się jako mollowy akord septymowy na tym samym basie, czyli `[Am7/C]`, a nie `[C6]`. Dozwolone są też popularne pisownie `CM7`, `C^7`, `Cmin7`, `Cø7` i `C°7`.

```tonalscript
<4/4> <1=C>
<1> [Dm7] [G7] [Cmaj7]- |
```

### Funkcje harmoniczne

Funkcja nazywa akord według jego roli w tonacji. Wielka litera oznacza akord durowy, a mała molowy. Litery pochodzą z niemieckiej teorii funkcji.

| Zapis | W C-dur |
| --- | --- |
| `T` `S` `D` | Tonika C, subdominanta F, dominanta G (durowe) |
| `t` `s` `d` | c-moll, f-moll, g-moll |
| `DD` / `SS` | Dominanta dominanty (D-dur) / subdominanta subdominanty (B♭-dur) |
| `Tp` `Sp` `Dp` | Molowe akordy paralelne (*Parallelklang*, z tonacji równoległej): a-moll, d-moll, e-moll |
| `TP` | A-dur |
| `Tg` `Dg` | Kontrparalele (*Gegenklang*): e-moll, h-moll (Bm) |
| `N` / `n` | Półton wyżej: D♭-dur / d♭-moll |
| `Dv` | Akord zmniejszony: B D F |
| `Dvv` | Akord septymowy zmniejszony: B D F A♭. `DV` to ten sam akord. |

Jak każda litera po pierwszej przesuwa akord:

| Litera | Od akordu durowego | Od akordu molowego |
| --- | --- | --- |
| `p` / `P` | pryma o tercję małą w dół | pryma o tercję małą w górę |
| `g` / `G` | pryma o tercję wielką w górę | pryma o tercję wielką w dół |
| `N` / `n` | pryma o półton w górę | pryma o półton w górę |
| `v` | pryma o tercję wielką w górę, akord zmniejszony | ta sama pryma, akord zmniejszony |
| `v` po `v` | dodaje septymę zmniejszoną | |

Wielka litera pokrewieństwa daje akord durowy, a mała molowy. Zasady:

- Zapis funkcji ma najwyżej trzy litery, nie licząc `v`.
- Tylko `DD` i `SS` powtarzają literę. Każde inne `T`, `S` lub `D` zaczyna nowy akord: `TSD` to trzy akordy, `T S D`.
- Litery pokrewieństwa się nie powtarzają: `Tpp` nie jest akordem.
- Rytm stoi po literach funkcji: `T_` to akord o wartości ósemki, `T_S_D_` to trzy akordy ósemkowe.

**Barwa i septymy**, zapisywane po literach funkcji:

| Zapis | Akord na C |
| --- | --- |
| `T'` / `T"` | Akord septymowy C E G B♭ (C7) / z septymą wielką C E G B (Cmaj7) |
| `T~` | Kwarta zamiast tercji (sus4): C F G |
| `T9` | Sekunda zamiast tercji (sus2): C D G |
| `T99` | Akord zwiększony C E G♯ |
| `T8` / `T88` | Układ drop 2 / drop 3 |

```tonalscript
<4/4> <1=C>
<1> T Tp S D' | DD D T" T~ |
```

### Sopran–funkcja–bas (SFB)

Cyfra przed funkcją to **górny dźwięk**; akord buduje się pod nim. Cyfra po funkcji to **bas**. Oznaczenie basu na końcu wybiera przewrót zamiast wypisanego dźwięku basowego.

| Zapis | Wynik w C-dur |
| --- | --- |
| `5T` | C-dur z G na górze: G E C |
| `19T` | C5 na górze: C5 G4 E4 |
| `5T1.` | G na górze, w basie wypisane C4 |
| `19T18.` | C5 G4 E4 nad C3 |
| `T.` `T,` `T:` `T;` | W basie pryma, tercja, kwinta, septyma |
| `T/` `T\` | W basie sekunda, kwarta |

Oznaczenie basu umieszcza bas w najbliższym rejestrze pod akordem. Akord ma najwyżej cztery brzmiące dźwięki.

Górny dźwięk spoza trójdźwięku uzupełnia akord: `4T` to sus4 (C F G), `7T` dodaje septymę wielką, `6T` gra akord na 6. stopniu (a-moll, zapisywany `6Tp`), a `2T` zachowuje tercję i dodaje nonę (C E G D). Wyraźnie zapisany znak ma pierwszeństwo: `2T9` to sus2.

Harmonia trwa tyle, ile pierwszy górny dźwięk; jeśli go nie ma, tyle, ile pierwszy dźwięk basu; w przeciwnym razie tyle, ile wskazuje rytm samej funkcji (domyślnie ćwierćnutę).

```tonalscript
<4/4> <1=C>
<1> 5T1. 6S1. 5D'78. 19T1. | 19T, 6S. 5D: 19T. |
```

<a id="5-staves-and-layers"></a>

## 5. Pięciolinie i warstwy

| Znacznik | Pięciolinia |
| --- | --- |
| `<1>` `<2>` `<3>` | Pięciolinie ogólne w kluczu wiolinowym, w kolejności numerów |
| `<s>` `<a>` `<t>` `<b>` | Sopran, alt, tenor (klucz wiolinowy z 8 u dołu), bas |
| `<p>`, potem `<rh>` i `<lh>` | Fortepian: dwie pięciolinie, prawa i lewa ręka |
| `<g>` | Pięciolinia gitary z tabulaturą |
| `<d>` / `<r>` | Zestaw perkusyjny / perkusja na jednej linii |

Cyfra po literze wskazuje kolejną pięciolinię tego samego rodzaju (`<s2>`, `<rh2>`). Kropka dodaje niezależną warstwę (głos) na tej samej pięciolinii: `<s.2>`, `<rh.2>`. Brzmienie wybierają znaczniki instrumentów w osobnej linii: `<piano>`, `<organ>`, `<harpsichord>`, `<guitar>`, `<lute>`, `<drum>`, `<vocal>` i inne. Na pięciolinii `<g>` instrument określa też nazwę, klucz, strój i styl tabulatury: `<g> <lute>` pokazuje litery francuskie, `<g> <theorbo>` cyfry włoskie, a instrument melodyczny, np. `<g> <cello>`, nie ma tabulatury.

```tonalscript
<tempo=90> <4/4> <1=C>
<piano>
<p>
<rh> 3 5 19 5 | [135]--- |
<rh.2> 1- 1- | 0--- |
<lh> 18 58 18 58 | 18--- |
```

### Dwie ręce

Obie ręce instrumentu klawiszowego (`<rh>` i `<lh>`) same łączą się w parę. Dotyczy to każdego instrumentu na dwie ręce: fortepianu, fortepianu elektrycznego, organów, klawesynu i pozostałych. W jednej ręce zapisz nuty, a w drugiej funkcje bez cyfr. Funkcja bez cyfr to taka, przy której nie zapisano ani górnego dźwięku, ani basu.

Funkcja w lewej ręce stoi pod nutą prawej ręki. Lewa ręka gra akord, który da się objąć dłonią: bas w rejestrze basowym (mniej więcej E2–D3) i dwa dźwięki środkowe tuż nad nim, wszystko poniżej nuty prawej ręki.

```tonalscript
<4/4> <1=G>
<p>
<rh> 3 2 1 78 | 1--- |
<lh> T S D T | T--- |
```

Lewa ręka gra tu G2 D3 G3 pod B4, C3 E3 G3 pod A4, D3 F♯3 A3 pod G4 oraz G2 D3 B3 pod F♯4. To F♯4 jest dźwiękiem przejściowym, więc akord pozostaje zwykłą toniką.

Funkcja w prawej ręce stoi nad nutą lewej ręki. Ten dźwięk basowy wybiera przewrót (pryma, tercja, kwinta lub septyma; przy każdym innym dźwięku akord pozostaje w postaci zasadniczej), prawa ręka gra trzy górne głosy w układzie skupionym od F3 w górę, a bas gra wyłącznie lewa ręka.

```tonalscript
<4/4> <1=C>
<p>
<rh> 5 4 3 2 | 3 2 2 1 |
<rh.2> T-- T | S D T- |
<lh> 18 18 18 38 | 48 58 18- |
```

Drugie `T` wypada tu nad E3 i staje się `T,`. `D` nad septymą (F pod akordem G) to V⁴₂.

- Pod górnym dźwiękiem funkcja bez oznaczenia basu ma postać zasadniczą; oznaczenie basu lub wypisana cyfra basu nadal wybiera bas. Górny dźwięk, który nie jest składnikiem akordu (dźwięk przejściowy), wyznacza tylko rejestr.
- Gdy druga ręka pauzuje, akord pozostaje w niskim rejestrze i sam zawiera wszystkie swoje składniki.
- Warstwy łączą się według numerów (`<rh.2>` z `<lh.2>`); jeśli druga ręka nie ma warstwy o tym numerze, używana jest jej pierwsza warstwa. Gdy funkcje są w obu rękach, nic się nie łączy.
- Zapisane górne dźwięki, zapisany bas, oznaczenia basu i akordy w nawiasach pozostają dokładnie takie, jak je zapisano.

Inteligentny układ akordów (`<voicing=full>`) nadal wybiera spośród układów możliwych nad danym basem. Razem z `<doubling=omit>` sprawia, że górne głosy nie powtarzają dźwięku basu w żadnej oktawie, więc nigdy nie idą z basem w oktawach: w trójdźwięku zostają dwa pozostałe składniki (nad prymą w basie tercja i kwinta). `<fifth=omit>` opuszcza wtedy kwintę tylko tam, gdzie pozostają dwa górne składniki, jak w akordzie septymowym (tercja i septyma).

Podpisy akordów wszędzie stosują tę samą zasadę: gdy bas innej pięciolinii jest septymą zapisanego akordu, analiza odczytuje akord septymowy. Dzieje się tak również wtedy, gdy inteligentny układ akordów opuszcza kwintę.

### Pozostałe pięciolinie: `bass=` i `top=`

Pięciolinie, które nie są dwiema rękami jednego instrumentu, nigdy nie łączą się same: głosy chóru, pięciolinie numerowane, warstwy gitary. Tam wpisz w znaczniku nazwę warstwy, za którą ma iść akord. `bass=` stawia każdą funkcję bez cyfr nad nutą brzmiącą we wskazanej warstwie, tak jak prawa ręka stoi nad lewą; `top=` stawia ją pod nutą brzmiącą we wskazanej warstwie, tak jak lewa ręka stoi pod prawą.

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

Atrybut wpisz raz; w dalszych liniach tej warstwy użyj zwykłego znacznika. Warstwa przyjmuje albo `bass=`, albo `top=`. Między dwiema rękami atrybut jest potrzebny tylko wtedy, gdy mają się połączyć inaczej niż automatycznie.

Każda pięciolinia ma własny przebieg czasu. Pięciolinie wyrównuje się znacznikami taktów: wpisz `<m2>` przed drugim taktem każdej pięciolinii albo umieść samodzielną linię `<m2>` przed pięcioliniami danego systemu.

<a id="6-lyrics-chord-charts-and-score-text"></a>

## 6. Słowa, rozpiski akordów i tekst w nutach

Wiersze danych stoją pod pięciolinią, do której należą. Nazwa po `:` wskazuje pięciolinię wprost.

| Wiersz | Znaczenie |
| --- | --- |
| `<ly> …` | Słowa, jedna sylaba na nutę. `<ly:s>` to słowa dla sopranu, `<ly2:s>` to druga zwrotka. `<ly^:s>` drukuje wiersz nad pięciolinią. |
| `<ch> …` | Symbole akordów nad pięciolinią. Nie brzmią. |
| `<fn> …` | Funkcje pokazane cyframi rzymskimi pod najniższą pięciolinią. Nie brzmią. |
| `<tx> … </tx>` | Tekst w nutach, w jednej linii. |
| `<pd> …` | Pedał prawy (fortepian) lub wybrzmiewanie strun (gitara), jeden znak na nutę. Sam wiersz nie brzmi. |
| `<tb:g1> …` | Tabulatura gitarowa dla pięciolinii `g1` (rozdział 11). |

**Słowa.** Sylaby rozdzielaj spacjami i zachowaj kreski taktowe muzyki. Łącznik na końcu sylaby łączy ją z następną w jedno słowo (`Morn- ing`), `_` przedłuża poprzednią sylabę na kolejną nutę, a `*` pomija nutę. `^` po numerze zwrotki (`<ly^:s>`, `<ly2^:s.2>`) drukuje ten wiersz nad pięciolinią, na przykład gdy solo dzieli pięciolinię z chórem.

**Kolejne zwrotki.** `<ly2:s>` pod `<ly:s>` to druga zwrotka, `<ly3:s>` trzecia. Nuty z więcej niż jedną zwrotką powtarzają się same (część 7). `<lyric-repeat=off>` w linii ustawień wyłącza to: wszystkie zwrotki nadal są drukowane, a zapisane powtórzenia zachowują swoją liczbę.

**Rozpiski akordów.** W takcie złożonym z samych akordów dzielą one takt po równo: w 4/4 `[C] [G]` umieszcza G na trzeciej mierze. Jeśli w takcie jest znak przedłużenia, pauza lub znak rytmiczny, akordy mają rytm nut: akord bez oznaczenia trwa ćwierćnutę, każdy `-` przedłuża go o ćwierćnutę, a `0` to pauza ćwierćnutowa, więc `[C] - - [G]` umieszcza G na czwartej mierze. `·` ukrywa akord na jego mierze. Wiersz `<ch>` to tylko podpis; aby akordy zabrzmiały, zapisz je na pięciolinii.

**Kreski taktowe w wierszach.** Wiersze słów, akordów, funkcji i pedału powtarzają kreski taktowe swojej muzyki. `|`, `||`, `|]`, `|:`, `:|`, `:|*3`, `|>` i `>|` liczą się tam jako jedna kreska każda, w słowach także wtedy, gdy stykają się z wyrazem. Powtórzenia i volty ustala tylko linia muzyki. Aby wydrukować kreskę wewnątrz wyrazu, ujmij go w cudzysłów: `"a|b"`. Pusty takt w wierszu słów nie pomija nut: wpisz `*` dla każdej nuty bez sylaby.

**Funkcje w rozpisce.** `<fn> T | D' T |` podpisuje w C-dur I, V⁷, I. W wierszu `<fn>` `D` oznacza dominantę, a w wierszu `<ch>` `D` to akord D-dur. Wiersz `<fn>` ma taki sam rytm jak wiersz akordów: `<fn> T - - D |` umieszcza I na pierwszej mierze, a V na czwartej, natomiast `T_` lub `D__` skraca funkcję tak jak na pięciolinii. Nawiasy kwadratowe w wierszu `<fn>` oznaczają dosłowne symbole akordów; funkcje pisz bez nawiasów.

**Tekst w nutach.** `<tx> rit. </tx>` w osobnej linii trafia do pierwszego taktu linii muzyki zapisanej powyżej; `<tx> <m5> a tempo </tx>` wskazuje takt. Wpisany wewnątrz linii muzyki trafia na miarę, przy której stoi. Wejścia wykonawców, takie jak „Tutti”, „Solo”, „S solo” czy „Chor”, drukują się pogrubione, a wskazówki wykonawcze, takie jak „cresc.”, „dim.”, „rit.”, „poco a poco cresc.” czy „(cresc.)”, kursywą.

**Pedał.** Wiersz `<pd>` zawiera jeden znak na każde uderzenie nuty: `P` wciska prawy pedał na tej nucie (a wpisane ponownie, gdy pedał jest wciśnięty, zmienia go), `*` zwalnia go po tej nucie, a `-` pozostawia bez zmian. Takty można rozdzielać znakiem `|`. W fortepianie obie ręce mają wspólny pedał, drukowany jako Ped. z klamrą; na pięciolinii gitary ten sam wiersz pozwala nutom wybrzmiewać. Uwzględniają go odtwarzanie, eksport MIDI i wyjście MIDI (CC64). Nigdy nie zmienia nut. W organach, klawesynie i innych instrumentach klawiszowych bez prawego pedału wiersz zostaje w skrypcie, ale jest ukryty i nie działa.

```tonalscript
<tempo=84> <4/4> <1=C>
<p>
<m1>
<rh> 1 2 3 4 | 5 6 7 1̇ |
<pd:rh> P - - * | P - P - |
<lh> 1̣ - - - | 5̣ - - - |
```

**Wiersze wieloliniowe.** Wiersz słów, akordów lub pedału zamknięty własnym znacznikiem z ukośnikiem może zajmować kilka linii i jest czytany jako jeden wiersz: `<ly:1> …` … `</ly:1>`, `<ch> …` … `</ch>`, `<pd:rh> …` … `</pd:rh>`. Znaczników pięciolinii nigdy się nie zamyka. Wiersz tabulatury przechodzi do następnej linii bez znacznika zamykającego: linia bez znacznika tuż pod nim, zaczynająca się od chwytu, jest jego dalszym ciągiem (rozdział 11).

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

| Zapis | Znaczenie |
| --- | --- |
| `\|: … :\|` | Jedno powtórzenie (fragment brzmi dwa razy) |
| `:\|*3` | Fragment brzmi łącznie trzy razy (2–16) |
| `\|>` … `:\|` | Pierwsza volta. Druga volta następuje po znaku powtórzenia; `>\|` zamyka dłuższą drugą voltę, a `>\|\|` dodatkowo domyka jej klamrę. |
| `%` | Powtarza poprzedni takt; stoi w takcie sam, także w wierszach perkusji |
| `\|\|` | Podwójna kreska taktowa |
| `\|]` | Kreska końcowa |
| `<m8><d.c. al fine>` | Skoki w danym takcie: `<segno>`, `<coda>`, `<fine>`, `<to coda>`, `<d.c.>`, `<d.s.>`, `<d.c. al fine>`, `<d.c. al coda>`, `<d.s. al fine>`, `<d.s. al coda>` |
| `<m1> @[A]` | Część A od taktu 1. `@[>ABBA]` ustala kolejność odtwarzania. |

```tonalscript
<4/4> <1=C>
<1> |: 1 2 3 4 |> 5 4 3 2 :| 1--- ||
```

**Powtórzenia zwrotek.** W każdym głosie pieśni automatyczne powtórzenie biegnie od pierwszego do ostatniego taktu, w którym jedna nuta ma co najmniej dwie zwrotki, razem ze wszystkimi taktami pomiędzy nimi. Jeśli takie fragmenty nakładają się w różnych głosach, mają wspólne powtórzenie. Największa liczba zwrotek przy jednej nucie określa, ile razy fragment zabrzmi, najwyżej 16. Zapisane powtórzenie ma pierwszeństwo, gdy nakłada się na inny zakres taktów. Przy tym samym zakresie obowiązuje większa liczba, ale przy pierwszej i drugiej volcie zostaje liczba zapisana. Tutaj muzyka brzmi dwa razy, raz na każdą zwrotkę:

```tonalscript
<4/4> <1=C>
<s> 1 2 3 4 | 5 4 3 2 | 1--- |]
<ly:s> Morn- ing light is | shin- ing on the | hill. |]
<ly2:s> Eve- ning light is | fad- ing on the | hill. |]
```

Łuk przedłużający (`~`) na pierwszej nucie drugiej volty przedłuża nutę zapisaną przed pierwszą voltą, a nie ostatnią nutę pierwszej volty. Tutaj w obu voltach trwa C z drugiego taktu:

```tonalscript
<3/4> <1=C>
<1> |: 3 2 1 | 1-- |> 1~- 3 :| 1~-- ||
```

<a id="8-octave-signs"></a>

## 8. Znaki oktawowe

Po `<+8>` dalsza muzyka tej pięciolinii brzmi oktawę wyżej, a w nutach pojawia się 8va; po `<-8>` oktawę niżej, z oznaczeniem 8vb. `<+0>` przywraca zwykły rejestr. Każdy znak zastępuje poprzedni, znaki nigdy się nie sumują i nie mają znacznika zamykającego.

```tonalscript
<4/4> <1=C>
<1> 1 2 <+8> 1 2 | <+0> 1 2 <-8> 1 2 | <+0> 1--- |
```

<a id="9-articulation-and-expression"></a>

## 9. Artykulacja i ekspresja

Łuk frazowy (legato) zapisuje się pojedynczymi gwiazdkami wokół dwóch lub więcej nut. Każde inne oznaczenie to przedrostek w nawiasie klamrowym, wpisany bezpośrednio przed nutą, akordem lub funkcją, której dotyczy. Przedrostki można łączyć: `{mf}{st}1`, `{p}*1_2_ 3*`.

| Zapis | Znaczenie |
| --- | --- |
| `*1_2_ 3*` | Łuk frazowy (legato) |
| `{st}` `{te}` `{ac}` `{ma}` `{fe}` | Staccato, tenuto, akcent, marcato, fermata |
| `{ppp}` … `{fff}` | Dynamika: `{ppp}` `{pp}` `{p}` `{mp}` `{mf}` `{f}` `{ff}` `{fff}` |
| `{(p)}` … `{(f)}` | Dynamika redakcyjna: brzmi jak zwykła, drukuje się w nawiasie |
| `3 {br}4` | Znak oddechu po 3: zapisz go przed nutą następującą po oddechu |
| `3 {cs}4` | Cezura po 3, zapisywana tak samo |
| `{ap}[531]` | Akord arpeggio |
| `{2}1` `{32}1` | Przednutki |
| `*{2}3*` | Łuk od przednutki do nuty głównej; gwiazdki obejmują tylko tę parę |
| `{tr}3` | Tryl z górną sekundą z gamy; `{tr#}` / `{trb}` zmieniają ją chromatycznie |
| `{mo}` / `{mo/}` | Mordent górny / dolny |
| `{tm}` `{tm/}` `{tm//}` | Tremolo trzydziestodwójkami, ósemkami, szesnastkami |
| `{tn}5` / `{tn/}5` | Obiegnik / obiegnik odwrócony; `{tn#}` / `{tnb}` zmieniają chromatycznie górną sekundę |
| `{cr}1` … `{/cr}4` | Widełki crescendo; `{/cr}` zamyka je przed nutą, na której się kończą |
| `{dim}1` … `{/dim}4` | Widełki diminuendo, zamykane tak samo |
| `{sf}` `{sfz}` `{rf}` `{rfz}` `{fp}` | Akcent dynamiczny na jednej nucie; po `{fp}` dalej obowiązuje piano |
| `{fe}0` `{f}0` | Fermata lub dynamika na pauzie |
| `{ca}4` / `{(ca)}4` | Ostrzegawczy znak chromatyczny, zwykły lub w nawiasie; brzmienie się nie zmienia |
| `{f0}` … `{f5}` | Numer palca (0 = pusta struna); w akordzie po jednej cyfrze na dźwięk, od dołu: `{f1-4}[135]` |
| `{s1}` … `{s6}` | Numer struny w kółku; `{f2}{s3}5` łączy oba oznaczenia |
| `·` `·_` `·'` | Niewidoczna pauza: zachowuje czas warstwy i niczego nie drukuje, także wewnątrz grupy nieregularnej: `(1_·_3_)` |

Akcenty brzmią głośniej, a nuty staccato trwają o połowę krócej. Solowe smyczki oraz instrumenty dęte drewniane i blaszane kształtują je jak żywi muzycy: staccato zrywa się i od razu gaśnie, akcent zaczyna się mocno i łagodnieje. Widełki kończą się też przed następnym oznaczeniem dynamicznym lub następnymi widełkami w tej samej partii. Dynamika działa we własnym głosie; głos bez własnej dynamiki przejmuje oznaczenia innych głosów swojej pięciolinii. `<groove=swing>` i `<groove=inegal>` zmieniają wykonanie, a nie zapis. Swing opóźnia każdą nutę zaczynającą się na słabej ósemce, także po nucie z kropką, po łuku przedłużającym lub po pauzie.

W widoku cde pełne oznaczenie ma pierwszeństwo przed przednutką: `{f}g` to dźwięk g w forte. Przednutkę f zapisuje się jako `{f_}g`.

```tonalscript
<4/4> <1=C>
<1> {p}*1_2_ 3* {st}5 {ac}5 | {2}1 {tr}3 {ap}[531] {fe}19 |
```

```tonalscript
<3/4> <1=G>
<1> {p}1 {cr}3 5 | {/cr}{f}19' {tn}7_ 19 | {dim}5 4 3 | {/dim}{p}2- {fe}0 |
<1.2> 1- · | {sfz}5- · | 1 {ca}4 5 | {fp}5- 0 |
```

**Więcej znaków dla instrumentów klawiszowych.** Te znaki pochodzą z drukowanych wydań na instrumenty klawiszowe. Ozdobniki używają dźwięków tonacji i mieszczą się w zapisanej wartości nuty.

| Zapis | Znaczenie (przykładowe dźwięki w C-dur) |
| --- | --- |
| `{mo~}5` | Długi mordent górny: G A G A G |
| `{mo+}5` | Mordent górny zakończony od dołu: G A G F G |
| `{upprall}5` | Od dolnej sekundy, potem dwa razy od góry: F G A G A G |
| `{upmordent}5` | Tak samo, z jeszcze jednym wejściem od dołu na końcu: F G A G A G F G |
| `{downprall}5` | Od góry, przez dolną sekundę: A G F G A G |
| `{downmordent}5` | Tak samo, z jeszcze jednym wejściem od dołu na końcu: A G F G A G F G |
| `{prallmordent}5` | Dwa razy od góry, potem raz od dołu: A G A G F G |
| `{downprall+}5` | `{downprall}` z dolną sekundą podwyższoną o półton: A G F♯ G A G |
| `{prallmordent+}5` | `{prallmordent}` z obiema sekundami podwyższonymi o półton: A♯ G A♯ G F♯ G |
| `{mordentturn}5` | Mordent dolny, a po nim opóźniony obiegnik |
| `5 {lateturn+}5~` | Obiegnik na nucie z łukiem przedłużającym: przez pierwszą jedną trzecią wartości dźwięk trwa, potem następuje obiegnik z obiema sekundami podwyższonymi o półton |
| `{ap+}[531]` | Jedno arpeggio od najniższego do najwyższego dźwięku przez obie ręce; zapisz je przy akordzie każdej ręki |
| `{lowerstaff}58` | W `<rh>`: drukuje nutę na pięciolinii lewej ręki. Nadal gra ją prawa ręka. |
| `:\|{fe}` | Fermata nad i pod znakiem repetycji w partii klawiszowej. Jest tylko drukowana; żadna nuta się nie wydłuża. |

```tonalscript
<4/4> <1=C>
<p>
<rh> |: {upprall}5 {downmordent}5 {prallmordent}5- | *{2}3* 5 {lateturn+}5~ {lowerstaff}58 | {ap+}[531]--- :|{fe}
<lh> |: 18- 38- | 18- 58- | {ap+}[188588]--- :|{fe}
```

**Zakresy.** Znacznik zamykający po ostatniej nucie rozciąga `{st}`, `{te}`, `{ac}`, `{ma}`, `{ap}` lub `{fe}` na wszystkie nuty aż do tego miejsca: `{st}1 2 3 4{/st}`. Przedrostek bez własnego zamknięcia nadal dotyczy jednej nuty. Zakresy mogą przekraczać kreski taktowe i nakładać się na siebie: `{st}{ac}1 2{/ac} 3{/st}`. Dynamika nie ma zakresów, bo obowiązuje do następnego oznaczenia.

```tonalscript
<4/4> <1=C>
<1> {st}1 2 3 4{/st} | {ac}5 5{/ac} {te}3 3{/te} | {st}{ac}1 2{/ac} 3{/st} 4 | 1--- |
```

**Nuty orientacyjne (cue)** są grane, ale nie śpiewane, na przykład wstęp zapisany na pięciolinii wokalnej. `{cu}` … `{/cu}` drukuje je w zwykłej wielkości, a `{cu-}` … `{/cu-}` małe. Gra je fortepian, Chimera nigdy ich nie śpiewa, a wiersze słów je pomijają, więc nie trzeba wpisywać dla nich `*`. Gdy nuty orientacyjne nakładają się na śpiewane, zapisz je w innej warstwie (`<s.2>`).

```tonalscript
<tempo=88> <4/4> <1=C>
<s> <vocal> {cu-}5 6 7 19{/cu-} | 1 2 3- |
<ly:s> | Morn- ing light |
```

`{br}` i `{cs}` należą do poprzedniej nuty pięciolinii i wymagają nuty po sobie; nie zmieniają przebiegu czasu. Fragment chóralny ze słownym określeniem tempa, dynamiką redakcyjną, oddechem, cezurą i słowami nad pięciolinią:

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

`<d>` to zestaw perkusyjny, a `<r>` to perkusja na jednej linii. Na `<d>` każdy instrument ma swoją literę; cyfry 1–9 wpisują te same litery.

| Klawisz | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Litera | `k` | `s` | `x` | `l` | `m` | `h` | `c` | `r` | `o` |
| Brzmienie | stopa | werbel | zamknięty hi-hat | niski tom | średni tom | wysoki tom | crash | ride | otwarty hi-hat |

Wielka litera dodaje akcent (`S`). `[kx]` to uderzenie jednoczesne, `(k_s_x_)` to triola, `{s}s` to uderzenie z przednutką, `{tm}s` to tremolo werbla, a `0` to pauza. `·` pozostawia miarę bez dźwięku i nie rysuje pauzy. `<ly:d>` zapisuje układ rąk, na przykład `R L R L`. Inne uderzenia: `sb` ghost note na werblu, `s#` cross-stick, `kb` akustyczny bęben basowy, `xb` hi-hat nogą, `r#` kopułka ride’a, `c#` splash i `rb` talerz china.

Na `<r>` cyfry oznaczają instrumenty perkusyjne. `b` lub `#` po cyfrze daje inne brzmienie:

| Cyfra | sama | z `b` | z `#` |
| --- | --- | --- | --- |
| `1` | marakasy | cabasa | vibraslap |
| `2` | krowi dzwonek | niskie agogô | wysokie agogô |
| `3` | trójkąt otwarty | trójkąt tłumiony | niska conga |
| `4` | wysoki bongos | niski bongos | wysoka conga otwarta |
| `5` | krótkie güiro | wysoka conga tłumiona | długie güiro |
| `6` | wysoki blok drewniany | niski blok drewniany | wysoki timbal |
| `7` | klaśnięcie | krótki gwizd | długi gwizd |
| `8` | klawesy | cuíca tłumiona | niski timbal |
| `9` | tamburyn | tamburyn tłumiony | cuíca otwarta |

Litery zestawu perkusyjnego działają także na `<r>`, a `t` oznacza tam tamburyn. Na `<d>` instrument perkusyjny zapisuje się nazwą w nawiasie klamrowym, na przykład `{claves}`, `{hi-bongo}` lub `{hand-clap}`.

**Oznaczenia wykonawcze.** Oba wiersze przyjmują `{ac}`, `{ma}`, `{st}`, `{te}`, `{fe}` oraz dynamikę, widełki i zakresy z części 9: `{mf}c--- | {f}c--- |` lub `{st}1 2{/st} {ac}8 {fe}0 |`. Akcent wzmacnia to samo brzmienie. Łuków legato i ozdobników o określonej wysokości, takich jak `{tr}`, tutaj się nie używa.

```tonalscript
<tempo=100> <4/4>
<drum>
<d> [kx]_ x_ [sx]_ x_ [kx]_ x_ [Sx]_ x_ | k s k s | k k s 0 |
<r> {mf}9_ 9_ {ac}9 9_ 9_ {ac}9 | 1_ 1_ 8 1_ 1_ 8 | {st}2 2b{/st} 7 0 |
```

<a id="11-guitar-tab"></a>

## 11. Tabulatura gitarowa

Wiersz tabulatury podaje dokładne struny i progi. Chwyt w nawiasie klamrowym wymienia struny od najniższej (struna 6) do najwyższej (struna 1); `-` oznacza strunę, której się nie gra, a `x` uderzenie stłumione. Progi 0–11 to `0123456789AB`; kropka nad znakiem dodaje 12.

Po chwycie wpisz `_` lub `__`. Script umieszcza jedną lub dwie kreski pod każdym granym progiem i każdym stłumionym `x`. Na przykład `{-3----}_` zmienia się w `{-3̲----}`, a `{0--23-}__` w `{0̳--2̳3̳-}`. Ósemkę z kropką wpisz jako `_'`. Apostrof stoi tylko raz, za nawiasem zamykającym, jak w `{-3̲----}'` lub `{-3̲2̲0̲1̲0̲}'`. Ćwierćnutę z kropką zapisz jako `{x32010}'`. Znak `-`, który przedłuża dźwięk, stoi na końcu, jak w `{x32010}'-`.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
```

`<tuning=E2 A2 D3 G3 B3 E4>` i `<capo=2>` ustawiają strój i kapodaster przed tabulaturą. W widoku cde te same progi zapisuje się literami (`{-dcaba}`). Pełną gramatykę tabulatury, także dla lutni i podwójnych chórów strun, znajdziesz w opisie tabulatury w edytorze.

Wiersz tabulatury może przejść do następnej linii: linia tuż pod nim zaczynająca się od chwytu jest jego dalszym ciągiem i nie potrzebuje nowego znacznika. Krótki nawias, taki jak `{ff}` lub `{2}`, na początku linii to oznaczenie ekspresji lub przednutka, a nie chwyt.

```tonalscript
<tempo=80> <4/4> <1=C>
<guitar>
<tb:g1> {-32010}--- | {3x0003}--- |
{-x0232}--- | {-32010}--- |
```

Dwie kropki nad znakiem dodają 24. Cyfra przed chwytem przypisuje dany dźwięk do wskazanych strun: `<tb:g1> 1{----1-} 3{----5-} |`.

Na pięciolinii gitary numery palców i strun (rozdział 9) sterują automatyczną tabulaturą: `{f0}` oznacza pustą strunę, `{f1}`–`{f4}` dźwięk dociskany na progu, a `{sN}` strunę N. Pozycje wpisane w tabulaturze nie są zmieniane.

<a id="12-document-options"></a>

## 12. Opcje dokumentu

| Znacznik | Działanie |
| --- | --- |
| `<voicing=full>` | Inteligentny układ akordów (Smart voicing): funkcje wybierają płynne prowadzenie głosów w całej frazie. Zapisane dźwięki górne i basowe się nie zmieniają. |
| `<voicing=off>` | Domyślnie: każda funkcja ma układ skupiony pod swoim górnym dźwiękiem. Jeśli cztery głosy nie mieszczą wszystkich dźwięków, najpierw odpada kwinta czysta, potem pryma akordu septymowego. Tercja i septyma zostają, a powiadomienie informuje o brakującym dźwięku. |
| `<fifth=omit>` / `<fifth=keep>` | Inteligentny układ akordów może opuścić kwintę czystą / zachowuje ją |
| `<doubling=omit>` / `<doubling=allow>` | Głosy środkowe nie dwoją składników akordu / dwojenie dozwolone |
| `<third=omit>` | Układ jak w power chordzie (bez tercji) |
| `<temperament=just>` | Strój odtwarzania: `equal` (domyślnie), `just`, `pythagorean`, `meantone`, `meantone8`, `vallotti` |
| `<concert-pitch=415>` | Częstotliwość A4 w Hz, 380–480 (domyślnie 440) |

Bez znaczników kwinty, dwojenia i tercji tryb Full zachowuje pełne akordy. Jeśli wpiszesz choć jeden z nich, podaj zarówno `fifth`, jak i `doubling`, żeby wynik był jednoznaczny.

<a id="13-typed-and-displayed-forms"></a>

## 13. Formy wpisywane i wyświetlane

Edytor pokazuje niektóre znaki jako symbole łączone. Obie pisownie znaczą to samo i w pliku możesz użyć dowolnej z nich.

| Wpisujesz | Widzisz |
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

Znak chromatyczny jest zapisywany jako jedna kreska łączona na stałym miejscu, niezależnie od kolejności wpisywania: `4#9`, `49#` i `4̇#` zmieniają się w `4̸̇`, a `3b9` w `3̶̇`. Aby znaleźć w zapisanym pliku krzyżyki lub bemole, szukaj tej kreski (U+0338 to krzyżyk, U+0336 to bemol). Tekst wklejony jako złożone znaki Unicode, na przykład `ḃ` lub `ḅ`, jest czytany jako `b` z łączoną kropką oktawy.

<a id="14-writing-a-correct-script"></a>

## 14. Jak napisać poprawny skrypt

Ten rozdział zbiera błędy, które ludzie i asystenci AI popełniają najczęściej, oraz zasady, które pozwalają ich uniknąć.

### W której oktawie leży cyfra

Same cyfry `1`–`7` mieszczą się w jednej oktawie: zaczyna się ona na tonice, która leży na c razkreślnym (C4) lub powyżej niego, ale poniżej C5. `8` i `9` po cyfrze przenoszą ją o oktawę w dół lub w górę; nigdy nie są stopniami.

| Tonacja | `1` | `5` | `7` | `18` | `58` | `188` |
| --- | --- | --- | --- | --- | --- | --- |
| C-dur | C4 | G4 | B4 | C3 | G3 | C2 |
| G-dur | G4 | D5 | F♯5 | G3 | D4 | G2 |
| F-dur | F4 | C5 | E5 | F3 | C4 | F2 |
| a-moll (`<1=Am>`) | A4 | E5 | G♯5 | A3 | E4 | A2 |

Żadna pięciolinia nie przenosi rejestru za ciebie: `1` na `<b>` lub `<lh>` to ta sama wysokość co `1` na `<s>`. Bas i lewą rękę zapisuj z `8` lub `88`. Typowe skale głosów, w cyfrach dla C-dur: sopran `1`–`59` (C4–G5), alt `58`–`29` (G3–D5), tenor `18`–`5` (C3–G4), bas `388`–`1` (E2–C4); lewa ręka fortepianu mniej więcej `188`–`1` (C2–C4). Symbole akordów zapisane na pięciolinii (`[C]`, `[Am]`) na każdej pięciolinii brzmią w okolicy c razkreślnego, dlatego lewą rękę i bas zapisuj cyframi.

### Liczenie taktu

Każdy takt licz w ćwierćnutach. Suma musi się zgadzać z metrum: 2/4 = 2, 3/4 = 3, 4/4 = 4, 2/2 = 4, 6/8 = 3, 9/8 = 4½, 12/8 = 6. Krótszy jest tylko przedtakt `<m0>`.

| Takt w 4/4 | Obliczenie | |
| --- | --- | --- |
| `4_ 3_ 2 1-` | ½ + ½ + 1 + 2 = 4 | dobrze |
| `3- 2 1-` | 2 + 1 + 2 = 5 | o jedną miarę za dużo |
| `1' 2_ 3-` | 1½ + ½ + 2 = 4 | dobrze |

W 6/8 miarą jest ćwierćnuta z kropką: `1' 2'`, `1_2_3_ 4_5_6_` i `1--` to pełne takty.

```tonalscript
<tempo=60> <6/8> <1=Bb>
<m1>
<p>
<rh> {p}*1_2_3_* 5' | {st}5_4_3_{/st} 2' | {mf}{cr}*3_4_5_* 6' | {/cr}{f}19-- |
<lh> 188' 588' | 488' 188' | 688' 488' | 188-- |
```

### Słowa dopasowane do nut

W każdym takcie liczba sylab wraz ze znakami `_` i `*` musi być równa liczbie nut; pauzy i druga nuta łuku przedłużającego nie dostają sylaby. W wierszu słów zachowaj kreski taktowe muzyki. W tekstach koreańskich, japońskich i chińskich na jedną nutę przypada jeden znak, a znaki rozdziela się spacjami.

### Volty

`|>` oznacza tylko początek pierwszej volty, którą zamyka `:|`. Druga volta zaczyna się zaraz po tym znaku powtórzenia i nie ma znaku otwierającego: `|: 1 2 3 4 | 4 3 2 1 |> 2 3 2 5 :| 2 3 1- ||`. Tylko druga volta dłuższa niż jeden takt wymaga na końcu `>|` (lub `>||`). Łuk przedłużający prowadzący do drugiej volty (`~` na jej pierwszej nucie) przedłuża nutę sprzed `|>`.

### Gitara

Wiersz tabulatury to cała partia gitary: drukuje nuty i tabulaturę oraz brzmi. Nie zapisuj tych samych akordów jeszcze raz w linii pięciolinii `<g>`, bo gitara zagra je podwójnie. W chwycie `-` to struna, której się nie gra, a `x` to stłumione, perkusyjne uderzenie: zwykły akord D na pustych strunach to `{--0232}`, a nie `{xx0232}`.

### Krótka lista kontrolna

1. Jest linia ustawień z tempem, metrum i tonacją; tonacje molowe kończą się na `m`.
2. Każda linia muzyki zaczyna się od znacznika pięciolinii; `<p>`, `<guitar>` i `<drum>` stoją same w swojej linii.
3. Każdy takt każdej pięciolinii zgadza się z metrum, a wszystkie pięciolinie systemu mają tyle samo taktów.
4. Bas i lewa ręka używają `8` lub `88`; głosy zachowują kolejność i skalę.
5. W tonacjach molowych `3b`, `6b` i `7b` dają gamę molową naturalną; `7` tylko jako dźwięk prowadzący.
6. Słowa zgadzają się z nutami w każdym takcie.

---

Gramatyka TonalScript © 2026 projekt TonalScript. Ten dokument jest udostępniony na licencji [Creative Commons Uznanie autorstwa 4.0 Międzynarodowe (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). Możesz go udostępniać i adaptować, także komercyjnie, pod warunkiem uznania autorstwa. Licencja nie obejmuje nazw „TonalScript” i „TonalPad”.
