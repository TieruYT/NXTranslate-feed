# Import spolszczenia z ZIP-a autora

Pobierz oryginalne wydanie **na Switcha** od autora. [Importer na PC](https://raw.githubusercontent.com/TieruYT/NXTranslate-feed/main/import_sd.py) działa lokalnie i wymaga Pythona 3.11 lub nowszego. Nie wysyła plików do sieci. Wybiera pliki dla konsoli i przygotowuje folder na kartę SD. Każdy profil rozpoznaje konkretny ZIP po sumie SHA-256. Po zmianie paczki przez autora narzędzie odmówi importu do czasu sprawdzenia nowego wydania.

> **Aktualizacja (NX Translate 0.15.0+):** **Metroid Prime Remastered** (`1.0.0`), **Well Dweller** (`1.0.2`) oraz **Final Fantasy Tactics: The Ivalice Chronicles** (`1.2.0`) są już dostępne bezpośrednio w katalogu Wi-Fi (`47` gier). Pobierzesz je przyciskiem **R** w aplikacji bez ręcznego importu na PC.

| Gra i źródło ZIP | Autor | Wymagana gra | Wskazówki |
|---|---|---|---|
| [Bayonetta](https://vetspolszczenia.pl/projekt.html?id=bayonetta) | Vetix | 1.1.0 | English |
| [Bayonetta 2](https://vetspolszczenia.pl/projekt.html?id=bayonetta-2) | Vetix | 1.2.0 | English |
| [Bayonetta 3](https://vetspolszczenia.pl/projekt.html?id=bayonetta-3-nintendo-switch) | Vetix | 1.2.0 | English |
| [Fire Emblem Engage](https://vetspolszczenia.pl/projekt.html?id=fire-emblem-engage) | Vetix i Undertaker | 2.0.0 | Tłumaczenie 1.0 |
| [Final Fantasy I–V Pixel Remaster](https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii) | Vetix | 1.2.0 | Osobny ZIP do każdej części. Wybierz Polski w grze. |
| [Final Fantasy VI Pixel Remaster](https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii) | Vetix | 1.2.1 | Wybierz Polski w grze. |
| [Metroid Prime Remastered](https://gamebanana.com/mods/758656) | SianokosyNadBugiem | 1.0.0 | **W katalogu Wi-Fi (0.15.0+)** • English |
| [The Legend of Zelda: Tears of the Kingdom](https://drive.google.com/drive/folders/1_RWpHVPf3gY0ZrVGkHQ36RmjSwAJgPzT?usp=sharing) | pogo | 1.4.3 | Wybierz ZIP 1.4.3-v3.2. Zawiera loader ExeFS. |

## Jak używać

1. Zapisz [import_sd.py](https://raw.githubusercontent.com/TieruYT/NXTranslate-feed/main/import_sd.py) na PC. Uruchom w jego folderze `py -3.11 import_sd.py` lub `python import_sd.py` w środowisku Python 3.11+. Okno wyboru plików korzysta z Tkintera.
2. Wybierz oryginalne archiwa, a następnie pusty folder na PC. Możesz również podać ścieżki bez okna, np. `python import_sd.py -o NX-SD "Moja gra.zip"`.
3. Zamknij grę. Zachowaj kopię wcześniejszych modów. Z wygenerowanego folderu `NX-<TitleID>-<wersja>` skopiuj **folder switch** do głównego katalogu karty SD. Zatrzymaj się, jeśli masz zastąpić istniejące pliki.
4. W [NX Translate 0.9.9](https://github.com/TieruYT/NXTranslate/releases/tag/v0.9.9) naciśnij **X** na okładkach, potem **ZL** na liście gier. Sprawdź zaznaczenie i zatwierdź. Zarządzanie instalacją otwiera **ZR** na liście.
5. **Wyjątek dla Zeldy**. Uruchom NX Translate z innej gry i wybierz **A** bezpośrednio na okładce Zeldy. Przed włączeniem loadera sprawdź wersję i źródło. Ponowne **A** cofa instalację. Program pozostawia ręczne mody bez zmian.

Sprawdziliśmy instalację i cofanie dla wszystkich 12 profili na symulowanej karcie SD. Test nie obejmował uruchomienia gier. Zachowaj instrukcje autorów i korzystaj z oryginalnych źródeł, w tym [strony VetSpolszczenia](https://vetspolszczenia.pl/regulamin).

## Paczki specjalne (`desktop/special.py`, 0.16.1+)

Od wersji **0.16.1** lokalny skrypt `desktop/special.py` w repozytorium `NXTranslate` obsługuje **14 paczek** (w tym `nro_patches`, wiele Title ID / DLC, `.xnb` i obie wersje Zeldy TOTK): **Stardew Valley (`1.6.15.13`, DNKSH Team / MartinJHN — [Nexus Mods 17173](https://www.nexusmods.com/stardewvalley/mods/17173), przetestowano na Switchu)**, **Saints Row III**, **L.A. Noire**, **Zelda: Tears of the Kingdom (`1.4.2` i `1.4.3`)**, **Fire Emblem: Three Houses**, **Unicorn Overlord**, **Tales of Eternia Remastered**, **Tales of Graces f Remastered**, **Trails in the Sky 2nd Chapter**, **Mario + Rabbids Kingdom Battle**, **Mario + Rabbids Sparks of Hope**, **Super Mario 3D All-Stars** oraz **Chrono Cross: The Radical Dreamers Edition**.

## Inne źródła

Poniższe projekty mają własne wymagania i nie działają w tym importerze.

- [Super Mario 3D All-Stars](https://gamebanana.com/mods/740655) — Gracek, gra 1.1.1, kilka identyfikatorów.
- [Super Mario Party Jamboree 2.4.0](https://gamebanana.com/mods/755966) — Alien2121, port z IPS. W katalogu Wi-Fi jest inne spolszczenie. Nie łącz obu wersji.
- [Shin Megami Tensei V: Vengeance](https://gamebanana.com/mods/533409) — Czoklit. Sprawdź instrukcję autora dotyczącą języka rosyjskiego.
- [Metal Gear Solid 4](https://bazarowespolszczenia.pl/gra/metal_gear_solid_4) — kofii12345. Wymaga sprawdzenia identyfikatora wydania.
- [Tales of Symphonia Remastered](https://talesofmaniac.pl/) — TalesOfManiac. Zależne od konkretnej wersji Atmosphère, modyfikuje moduł systemowy.
- [Portal 2](https://grajpopolsku.pl/forum/viewtopic.php?t=4344) — osobny proces dla PC.
- [South Park: The Stick of Truth](https://grajpopolsku.pl/forum/viewtopic.php?t=4619) — opis lokalnej metody dla wersji europejskiej.

## Projekty @masagrator

W [PLSwitchPatches](https://github.com/masagrator/PLSwitchPatches) znajduje się 9 plików IPS dla 8 gier. Dla Hotline Miami Collection są dwa pliki. To oddzielne projekty autora. Nie testowaliśmy tych łatek na Switchu. Przed zastosowaniem sprawdź wersję i identyfikator kompilacji.

| Gra | Wersja w repozytorium |
|---|---|
| Civilization VI | 1.2.2 |
| Divinity II | 1.0.5 (od 1.0.6 polski jest w menu gry) |
| Hotline Miami | 1.0.3 |
| Mages of Mystralia | 1.0.1 |
| Serial Cleaner | 1.0.1 |
| Sniper Elite V2 | 1.0.5 |
| Torchlight II | 1.0.3 |
| Wolfenstein II | 1.2 |

Dla Torchlight II sprawdź też oficjalny pakiet językowy. [FLiNSGM](https://github.com/masagrator/FLiNSGM) zawiera dokumentację dla twórców. Inne projekty autora obejmują [NieR: Automata](https://github.com/masagrator/NierAutomataPL), [Rubber Bandits](https://github.com/masagrator/RubberBanditsNX-PL), [Smoke and Sacrifice](https://github.com/masagrator/SmokeAndSacrificeNX-PL) i [Portal NX Side Loader](https://github.com/masagrator/PortalNXSideLoader).
