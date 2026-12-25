# NX Translate — Katalog Spolszczeń PL (Feed)

🇵🇱 **Polski (domyślny)** · 🇬🇧 [English](./README.en.md)

Oficjalne repozytorium podpisanego katalogu spolszczeń na Nintendo Switch dla aplikacji **[NX Translate](https://github.com/TieruYT/NXTranslate)** (od wersji `0.8.1`). Dzięki niemu konsola pobiera, weryfikuje i aktualizuje spolszczenia bezpośrednio przez Wi-Fi — bez komputera i bez ręcznego kopiowania plików.

- 📋 **[Pełna lista opublikowanych spolszczeń wg autorów (KATALOG.md)](./KATALOG.md)**
- 📦 **[Pliki katalogu — Release `feed`](https://github.com/TieruYT/NXTranslate-feed/releases/tag/feed)** (`catalog-v4.nxt` + zweryfikowane paczki `.nxt`)
- 📝 **[Formularz zgłoszeń i aktualizacji dla autorów (Issues)](https://github.com/TieruYT/NXTranslate-feed/issues/new/choose)**
- 🎮 **[Aplikacja NX Translate (kod i wydania `.nro`)](https://github.com/TieruYT/NXTranslate)**
- **[Import z ZIP-a autora](./IMPORT.md)** • 12 profili, w tym Zelda 1.4.3, Bayonetta i Final Fantasy Pixel Remaster.

---

## Jak używać na Nintendo Switch (dla graczy)

1. Pobierz [najnowszą wersję NX Translate](https://github.com/TieruYT/NXTranslate/releases/latest). Od 0.8.3 wystarczy jeden plik NRO w `sdmc:/switch/`.
2. Od **0.11.0** katalog zawiera **44 gry** wraz z portem Soul Reaver 1&2 Remastered autorstwa Tieru. Wersje 0.9.6–0.10.0 zachowują **43 gry**, w tym [siedem spolszczeń Pokémon](./KATALOG.md#pokémon-na-nintendo-switch). Wersja 0.9.5 ma 38 gier. Starsze wydania pobierają `catalog.nxt` z 34 grami. Bravely Default II wymaga wersji 1.0.0 i języka English. The House in Fata Morgana ma nieustaloną wersję docelową. Od 0.9.3 możesz uruchomić próbę przez **A → X** przy wybranej grze.
3. Zamknij gry, uruchom **dowolną grę z przytrzymanym `R`**, otwórz **NX Translate** w hbmenu i naciśnij **`R`**.
4. Na ekranie **Dashboardu**:
   - **`A` (`Spolszcz wszystkie`)** — pobiera i instaluje wszystkie zgodne spolszczenia dla Twoich gier.
   - **`X` (`Aktualizuj wszystkie`)** — aktualizuje już wgrane spolszczenia NX, gdy autor wypuści nowszą wersję.
   - **`Y` (`Przeglądaj katalog`)** — podgląd Twoich gier oraz pełnego katalogu.
   - **`ZR` (`Zarządzaj spolszczeniami`)** — cofanie spolszczenia do `Inbox`, ponowna instalacja lub usuwanie z `Inbox`.

---

## Jak zgłosić nowe spolszczenie lub aktualizację (dla autorów)

Chcemy, aby każdy autor miał pełną widoczność swojej pracy (autorstwo + bezpośredni link źródłowy) oraz najprostszy możliwy sposób na dostarczanie poprawek graczom.

### Krok po kroku:
1. **Sprawdź swoją grę w [KATALOG.md](./KATALOG.md)** (lub w opisie [Release `feed`](https://github.com/TieruYT/NXTranslate-feed/releases/tag/feed)):
   - Zobaczysz tam dokładny numer wydania, `Title ID` oraz status wersji gry.
   - Gry oznaczone **`⚠️ brak wersji`** są widoczne w katalogu, ale pomijane przy zbiorczej instalacji dopóki nie potwierdzimy dokładnej wersji gry (np. `1.0.1`).
2. **Otwórz [Formularz zgłoszeń (New Issue)](https://github.com/TieruYT/NXTranslate-feed/issues/new/choose)** i wybierz **Zgłoszenie / aktualizacja spolszczenia PL**.
3. **Wypełnij pola formularza:**
   - **Rodzaj zgłoszenia:** nowe spolszczenie / aktualizacja / potwierdzenie wersji gry,
   - **Tytuł gry** i **`Title ID`** (16 znaków hex, np. `0100FD8022DAA000`),
   - **Obsługiwane wersje gry** (np. `1.3.1` albo `1.0.0, 1.0.1`),
   - **Wersja spolszczenia** (np. `v1.2`),
   - **Autor / współautorzy** oraz **link do paczki** (GameBanana, MediaFire, Google Drive, wątek Discord),
   - **Zgoda na dystrybucję** w katalogu NX Translate.
4. **Co dzieje się dalej:**
   - Opiekun katalogu sprawdza paczkę (wymagany układ `atmosphere/contents/<TitleID>/romfs/...`, bez plików `exefs`).
   - Lokalnie generowany jest nowy podpisany `catalog-v4.nxt` (Ed25519) oraz plik `<sha256>.nxt`, a skrypt `desktop/publish_gh.py` wysyła na Release `feed` zmienioną paczkę oraz nowy indeks.
   - Gracze nie muszą nic ręcznie pobierać — przy kolejnym otwarciu **`R`** w NX Translate aplikacja wykrywa zmianę manifestu i wyświetla ją w **`[ X ] Aktualizuj wszystkie`** (np. `v1.1 -> v1.2`).

---

## Poza katalogiem Wi-Fi

- [11 paczek na kartę SD](https://github.com/TieruYT/NXTranslate-feed/releases/tag/sd-099) — cztery obsługuje NX Translate 0.9.9, siedem wymaga instalacji ręcznej. [Wersje, instrukcje i autorzy](./SD.md).
- [Importer ZIP i źródła](./IMPORT.md) — **14** paczek lokalnych (m.in. *Stardew Valley*, *Zelda TOTK*, *Fire Emblem: Three Houses*, *Unicorn Overlord*). Archiwa pobierasz samodzielnie od autorów. Tutaj znajdziesz także odnośniki do projektów @masagrator.
- [Pełna lista wszystkich obsługiwanych gier (197)](https://github.com/TieruYT/NXTranslate/blob/main/GRY.md) — katalog Wi-Fi (103), wbudowane IPS offline (52), paczki SD (22 wydań) i profile lokalne w jednym miejscu.
- **Zelda** — ZIP w wydaniu SD jest tylko do gry 1.4.2. Dla 1.4.3 użyj importera. Nie łącz wersji.

---

## Bezpieczeństwo katalogu Wi-Fi
- Katalog `catalog-v4.nxt` jest podpisany cyfrowo (**Ed25519**) — klucz prywatny nigdy nie opuszcza komputera opiekuna i nie znajduje się w repozytorium.
- Każdy plik w paczce jest sprawdzany sumą **SHA-256** przed przeniesieniem do `atmosphere/contents/`.
- NX Translate nigdy nie nadpisuje istniejących modów i pozwala w każdej chwili bezpiecznie cofnąć instalację.
