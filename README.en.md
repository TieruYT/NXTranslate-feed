# NX Translate — Signed Polish Translation Feed

🇵🇱 [Polski (domyślny)](./README.md) · 🇬🇧 **English**

Official signed static catalog repository for **[NX Translate](https://github.com/TieruYT/NXTranslate)** (`0.8.1+`) on modded Nintendo Switch consoles (Atmosphère). It enables direct Wi-Fi downloading, SHA-256 verification, and one-click updates without a PC.

- 📋 **[Full Published Catalog by Author (KATALOG.md)](./KATALOG.md)**
- 📦 **[Feed Release Assets (`feed`)](https://github.com/TieruYT/NXTranslate-feed/releases/tag/feed)** (`catalog-v4.nxt` + verified `.nxt` blobs)
- 📝 **[Submit a Translation or Update (Issues)](https://github.com/TieruYT/NXTranslate-feed/issues/new/choose)**
- 🎮 **[NX Translate App & Studio](https://github.com/TieruYT/NXTranslate)**
- **[Import original ZIPs on PC](./IMPORT.md)** • 12 profiles, including Zelda 1.4.3, Bayonetta and Final Fantasy Pixel Remaster.

---

## Using on Nintendo Switch (Players)

1. Download the [latest NX Translate release](https://github.com/TieruYT/NXTranslate/releases/latest). Starting with 0.8.3, place just the NRO in `sdmc:/switch/`.
2. Version **0.11.0** includes **44 games** with the Soul Reaver 1&2 Remastered port by Tieru. Versions 0.9.6–0.10.0 retain **43 games**, including [seven Pokémon translations](./KATALOG.md#pokémon-na-nintendo-switch). Version 0.9.5 retains 38 games. Earlier clients use the 34-game `catalog.nxt`. Bravely Default II targets 1.0.0 with English selected. The House in Fata Morgana has no confirmed target version. For a single trial in 0.9.3 or later, press **A → X** on its cover.
3. Close games, hold **`R`** while launching any game to open hbmenu with full RAM, start **NX Translate**, and press **`R`**.
4. From the **Dashboard**:
   - **`A` (`Install all`)** — downloads and installs all exact-version matches for your library.
   - **`X` (`Update all`)** — atomically updates already-installed NX Translate mods when newer versions are published.
   - **`Y` (`Browse catalog`)** — inspect your matches or toggle the full catalog.
   - **`ZR` (`Manage translations`)** — roll back to `Inbox`, reinstall offline, or delete `Inbox` copies.

---

## Submitting New Translations or Updates (Authors)

Every entry displays full author credits, release version, and a direct link to the original release thread/page.

1. Check your title's current status in **[KATALOG.md](./KATALOG.md)** (entries marked `⚠️ brak wersji` are visible in the catalog but excluded from batch install until an exact game version is confirmed).
2. Open **[New Issue](https://github.com/TieruYT/NXTranslate-feed/issues/new/choose)** and select **Zgłoszenie / aktualizacja spolszczenia PL**.
3. Fill in the game title, 16-char **`Title ID`**, verified **game version(s)**, **release version**, **author credit**, **download/source link** (`atmosphere/contents/<TitleID>/romfs/...` layout), and distribution consent.
4. Once verified, the maintainer signs an updated `catalog-v4.nxt` (Ed25519) locally and uploads the updated index and the changed `.nxt` blob to the `feed` release. Players on Switch immediately see the update under **`[ X ] Update all`**.

---

## Outside the Wi-Fi catalog

- [11 SD downloads](https://github.com/TieruYT/NXTranslate-feed/releases/tag/sd-099). Four support installation in NX Translate 0.9.9. Seven require manual installation. [Game versions, instructions and credits (Polish)](./SD.md).
- [ZIP importer and sources (Polish)](./IMPORT.md). Download the original ZIPs directly from the authors (**14** local packages, including *Stardew Valley*, *Zelda TOTK*, *Fire Emblem: Three Houses*, *Unicorn Overlord*). Also links to @masagrator’s projects.
- [Full list of all supported games (194)](https://github.com/TieruYT/NXTranslate/blob/main/GRY.md) — Wi-Fi catalog (102), built-in offline IPS (53), SD packs (19 releases) and local unlockers in one place.
- **Zelda** — the SD release ZIP is for game version 1.4.2 only. For 1.4.3 use the importer. Do not mix the files.

---

## Wi-Fi catalog security
- `catalog-v4.nxt` is signed with **Ed25519**; the private signing seed is kept strictly offline outside Git.
- Every file is verified against its **SHA-256** digest before activation in `atmosphere/contents/`.
- Existing user mods are never overwritten, and every installation can be rolled back cleanly.
