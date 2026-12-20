# Balonowa tabliczka – specyfikacja

Stan na: 2026-12-20. Wersja prototypu: artefakt Claude https://claude.ai/artifact/9bDCSxFKieorCY7MPf1fK3

## 1. Cel i użytkownicy

- **Cel:** utrwalenie tabliczki mnożenia 1–10 w krótkich, atrakcyjnych sesjach.
- **Gracze:** dzieci z ADHD i autyzmem atypowym, o przeciętnej inteligencji; główny problem to skupienie i motywacja.
- **Rodzic:** ustala nagrody, zasady i ustawienia; zatwierdza wymianę punktów.
- **Zasada nadrzędna:** dziecko ma zapamiętać działania, nie postacie. Działanie jest zawsze największym elementem ekranu, a postacie pojawiają się dopiero po rundzie.

## 2. Funkcje

### Rozgrywka
- Runda = 10 działań (ok. 2–3 min). Pauza: przycisk albo Spacja/Esc.
- Działanie u góry; 4 balony z odpowiedziami wznoszą się od dołu; trafienie rzutką.
- Złe odpowiedzi to typowe pomyłki (a×(b±1), (a±1)×b, wynik ±1/±10, przestawione cyfry).
- Po trafieniu: pełne działanie przez 1,3 s. Po błędzie: poprawne działanie i podświetlony dobry balon przez 2,6 s; to samo działanie wraca po 3 pytaniach.
- Kolejność czynników losowa (uczy przemienności).

### Tryby
- **Solo.**
- **We dwoje na jednym urządzeniu**, podzielony ekran: Pojedynek (osobne wyniki) albo Drużyna (wspólny wynik).
- Sterowanie: dotyk/mysz; klawiatura A S D F (lewy gracz) i H J K L (prawy), zapasowo 1–4 i 7–0.

### Punkty
- Dobra odpowiedź: +10; seria 3+ z rzędu: +15.
- Błąd: 0 pkt (opcjonalnie −5, wyłączone domyślnie). Uciekające balony: zawsze 0.
- Saldo nie spada poniżej 0.

### Poziom opanowania (każde mnożenie osobno; 3×7 i 7×3 to jedno, razem 55)
- Poziomy: −1 (nie było), 0 (do powtórki), 1, 2, 3, 4 (opanowane).
- Szybka poprawna (poniżej progu, domyślnie 6 s; do wyboru 4/6/8 s): +1 poziom.
- Awans na poziom 3 i 4 tylko, jeśli poprzednia szybka odpowiedź padła innego dnia. W praktyce opanowanie wymaga co najmniej 3 różnych dni.
- Wolna poprawna: bez zmian (z −1 na 0).
- Błąd lub ucieczka balonów: −2 poziomy (minimum 0).
- Losowanie ważone: wagi 8/5/3/2/1 dla poziomów 0–4; ostatnie 3 działania są wykluczone.

### Premie za opanowanie
- Pierwsze osiągnięcie poziomu 4 przez mnożenie: +50 pkt (konfigurowalne).
- Cała tabliczka (10 mnożeń danej liczby na poziomie 4): odznaka i +200 pkt (konfigurowalne).
- Każda premia przyznawana raz (lista `mdone`, `badges`).

### Postacie i taniec
- 4 własne postacie (Balonik Bimbo, Chmurka Puszek, Lis Rzutka, Robot Iks); wybór w zakładce Postępy.
- Taniec po rundzie, jeśli dobrych > złych (≥ 6/10); w trybie Drużyna liczy się suma. Jeden z 3 losowych układów. Robot pokazuje najszybciej trafione działanie.
- Przy „ogranicz ruch” animacje wyłączone.

### Nagrody
- Lista nagród z kosztem w punktach ustalana przez rodzica.
- Wymiana wymaga PIN-u rodzica; historia ostatnich 50 wymian.

### Dźwięki (panel rodzica)
- Włącz/wyłącz, głośność.
- Dobra odpowiedź: pierdnięcie (domyślnie, generowane Web Audio) / głos „Wow, perfect!” / dzwonek / cisza; opcja „tylko przy serii 3+”.
- Zła odpowiedź: głos „Coś słabo pierdzisz, [imię]!” (domyślnie; polski syntezator urządzenia, zapasowo głos Claude, dalej niski ton) / niski ton / cisza. Tekst wyświetlany też na ekranie.

### Postępy
- Mapa 10×10 w kolorach poziomów, odznaki 1–10, najbliższy cel („do odznaki ×N brakuje: …”), skuteczność, ostatnie rundy.

### Panel rodzica (za PIN-em)
- Profile dzieci: imię, tempo balonów (Wolno/Normalnie/Szybko), ćwiczone tabliczki, usuwanie.
- Nagrody, zasady (kara, próg czasu, premie), PIN, dźwięki.

## 3. Model danych

Przechowywanie: baza artefaktu (`db`) w prywatnej ścieżce użytkownika `data/users/<id>/`; poza claude.ai zapasowo `localStorage` (`bt_v1`).

Dokument `cfg`:
| Pole | Typ | Domyślnie |
|---|---|---|
| pin | hash tekstowy | '' (ustawiany przy pierwszym wejściu) |
| penalty | bool | false |
| sound | bool | true |
| vol | 0–100 | 70 |
| sndOk | fart / voice / chime / none | fart |
| voiceWhen | every / streak | every |
| sndBad | tease / low / none | tease |
| sndV | int (wersja migracji dźwięków) | 2 |
| fastMs | 4000 / 6000 / 8000 | 6000 |
| masterBonus | int | 50 |
| tableBonus | int | 200 |
| rewards | [{id, name, cost}] | Batonik 100, Naklejki 150, Mała zabawka 500 |
| log | [{d, who, name, cost}] (max 50) | [] |

Dokument `p_<id>` (profil dziecka):
| Pole | Opis |
|---|---|
| id, name, color | identyfikacja |
| tables | ćwiczone tabliczki, np. [2,3,4,5] |
| speed | 0.7 / 1 / 1.4 |
| hero | bimbo / puszek / rzutka / iks |
| points, total | saldo do wydania; suma zdobytych |
| facts | { "3x7": {b: poziom, n: próby, ok: dobre, d: data ostatniej szybkiej} } |
| mdone | mnożenia, za które przyznano premię |
| badges | tabliczki z odznaką |
| hist | [{d, ok, n, pts}] (max 60 rund) |

## 4. Znane ograniczenia prototypu

- Dane powiązane z kontem Claude osoby grającej; udostępnienie gry innej osobie = osobne, puste dane.
- PIN to blokada przed dzieckiem, nie zabezpieczenie (prosty hash, brak odzyskiwania).
- Kod jako jeden plik, krótkie nazwy zmiennych, brak testów jednostkowych – kod do weryfikacji pomysłu, nie do utrzymania.
- Dźwięk głosu zależy od syntezatorów mowy zainstalowanych na urządzeniu.
- Na Androidzie przypięcie aplikacji blokuje całą przeglądarkę, nie samą grę.

## 5. Otwarte punkty (zaproponowane, niewdrożone)

- Reset PIN-u bez utraty postępów (ukryty gest + działanie spoza tabliczki).
- Konfigurowalna punktacja za odpowiedź (+10 / seria / kara) w panelu rodzica.
- Zapominanie w czasie (spadek poziomu po długim braku powtórki).

## 6. Dziennik decyzji

| Data | Decyzja | Powód |
|---|---|---|
| 2026-12-20 | Strzelanie do balonów z liczbami zamiast do postaci | Uwaga na działaniu, nie na bohaterach |
| 2026-12-20 | Kara za błąd domyślnie wyłączona | Przy ADHD kara zniechęca szybciej niż brak nagrody |
| 2026-12-20 | Rundy po 10 działań | Krótkie sesje przy trudnościach ze skupieniem |
| 2026-12-20 | Własne postacie zamiast znanych | Prawa autorskie; postać wybierana przez dziecko w profilu |
| 2026-12-20 | Awans na poziom 3–4 wymaga nowego dnia; błąd −2 poziomy; próg czasu konfigurowalny | Opanowanie ma oznaczać pamięć trwałą; łagodniejsza kara za przypadkowe pomyłki |
| 2026-12-20 | Premie za opanowanie mnożeń i całych tabliczek, przyznawane raz | Nagroda za trwałe postępy, nie tylko za wynik sesji; brak „farmienia” |
| 2026-12-20 | Pierdnięcie za dobrą odpowiedź, głos z imieniem za złą | Decyzja rodzica; zabawny dźwięk nie nagradza już błędów |
| 2026-12-20 | Klasa postaci `.mascot` zamiast `.hero` | Naprawa kolizji nazw CSS, która rozbiła stronę startową |
