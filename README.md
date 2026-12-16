# NX Translate — Katalog Spolszczeń PL (Feed)

Oficjalny katalog podpisanych paczek spolszczeń na Nintendo Switch dla aplikacji **NX Translate** (od wersji `0.8.1`).

- 📋 **[Pełna lista opublikowanych paczek wg autorów (KATALOG.md)](./KATALOG.md)** — gry, `Title ID`, wersje wydań, wymagane wersje gier i linki źródłowe.
- 📦 **[Release `feed` (pliki `catalog.nxt` + `.nxt`)](https://github.com/TieruYT/NXTranslate-feed/releases/tag/feed)** — opis wydania zawsze zawiera aktualną tabelę wszystkich wgranych paczek.
- 📝 **[Zgłoś nowe spolszczenie lub aktualizację (Issues)](https://github.com/TieruYT/NXTranslate-feed/issues/new/choose)** — formularz dla autorów.

## Dla autorów spolszczeń — jak zgłosić aktualizację?
1. Sprawdź w **[KATALOG.md](./KATALOG.md)** lub w opisie **[Release `feed`](https://github.com/TieruYT/NXTranslate-feed/releases/tag/feed)**, jaka wersja Twojej paczki jest obecnie wgrana (oraz czy ma oznaczenie `⚠️ brak wersji`).
2. Przejdź do zakładki **Issues** → **New issue** → **Zgłoszenie / aktualizacja spolszczenia PL**.
3. Podaj nową wersję spolszczenia, potwierdzoną wersję gry i link do paczki. Po weryfikacji podpisujemy `catalog.nxt` i wrzucamy tylko zaktualizowany plik — gracze w **NX Translate 0.8+** od razu zobaczą ją w sekcji **Aktualizuj wszystkie**.

## Paczki oczekujące (nieobecne jeszcze w feedzie `romfs`-only)
Poniższe 11 tytułów z Discorda czeka na osobną obsługę wielo-ID, patchy `exefs`/`.ips` lub potwierdzenie `Title ID`:
- **Wiele Title ID / regionów:** *Mario + Rabbids Kingdom Battle* (`pogo`), *Mario + Rabbids Sparks of Hope* (`pogo`), *Super Mario 3D All-Stars* (`Gracek`)
- **Wymagają wsparcia `exefs`/`.ips` lub dodatkowych formatów:** *Chrono Cross* (`talesofmaniac`), *Fire Emblem: Three Houses* (`Niux`), *Tales of Eternia Remastered* (`talesofmaniac`), *Tales of Graces f Remastered* (`talesofmaniac`), *Tales of Symphonia Remastered* (`talesofmaniac`), *Trails in the Sky 2nd Chapter* (`pogo`), *Unicorn Overlord* (`pogo`), *The Legend of Zelda: Tears of the Kingdom 1.4.2/1.4.3* (`pogo`)
- **Brak potwierdzonego `Title ID`:** *The House in Fata Morgana* (`kofii`)

## Konfiguracja na Nintendo Switch (`NX Translate 0.8.1+`)
Skopiuj na kartę SD do `switch/NXTranslate/`:
- `cacert.pem` (zestaw certyfikatów CA)
- `online.txt`:

```text
https://github.com/TieruYT/NXTranslate-feed/releases/download/feed
75e0c3b232e95b03f33368155068d615f171bfb32ef2bb5ec1734ef743efc742
```

## Bezpieczeństwo
- Katalog `catalog.nxt` jest podpisany cyfrowo (**Ed25519**).
- Każdy plik w paczce jest weryfikowany przez **SHA-256** przed aktywacją.
- Aplikacja instaluje wyłącznie bezpieczne pliki danych w `romfs/` i nigdy nie nadpisuje istniejących modów użytkownika.
