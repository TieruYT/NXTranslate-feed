# NX Translate — Katalog Spolszczeń PL (Feed)

Oficjalny katalog podpisanych paczek spolszczeń na Nintendo Switch dla aplikacji **NX Translate** (od wersji `0.8.1`).

## Dla autorów spolszczeń — jak zgłosić nowe tłumaczenie lub aktualizację?
1. Przejdź do zakładki **Issues** i kliknij **New issue**.
2. Wybierz formularz **Zgłoszenie / aktualizacja spolszczenia PL**.
3. Wypełnij nazwę gry, `Title ID`, potwierdzone wersje gry, wersję spolszczenia oraz link do paczki (i zaznacz zgodę na publikację z pełnym oznaczeniem autorstwa).

Po weryfikacji paczki katalog (`catalog.nxt`) jest podpisywany kluczem Ed25519 i publikowany w sekcji **Releases (`feed`)**. Gracze zobaczą aktualizację automatycznie w aplikacji **NX Translate** na konsoli.

## Konfiguracja na Nintendo Switch (`NX Translate 0.8.1+`)
Skopiuj na kartę SD do `switch/NXTranslate/`:
- `cacert.pem` (zestaw certyfikatów CA)
- `online.txt` zawierający adres bazowy Release `feed` oraz klucz publiczny Ed25519:

```text
https://github.com/TieruYT/NXTranslate-feed/releases/download/feed
75e0c3b232e95b03f33368155068d615f171bfb32ef2bb5ec1734ef743efc742
```

## Bezpieczeństwo
- Katalog `catalog.nxt` jest podpisany cyfrowo (**Ed25519**).
- Każdy plik w paczce jest weryfikowany przez **SHA-256** przed aktywacją.
- Aplikacja instaluje wyłącznie bezpieczne pliki danych w `romfs/` i nigdy nie nadpisuje istniejących modów użytkownika.
