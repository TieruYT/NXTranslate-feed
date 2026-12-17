# NX Translate — Signed Polish Translation Feed

🇵🇱 [Polski (domyślny)](./README.md) · 🇬🇧 **English**

Official signed static catalog repository for **[NX Translate](https://github.com/TieruYT/NXTranslate)** (`0.8.1+`) on modded Nintendo Switch consoles (Atmosphère). It enables direct Wi-Fi downloading, SHA-256 verification, and one-click updates without a PC.

- 📋 **[Full Published Catalog by Author (KATALOG.md)](./KATALOG.md)**
- 📦 **[Feed Release Assets (`feed`)](https://github.com/TieruYT/NXTranslate-feed/releases/tag/feed)** (`catalog-v3.nxt` + verified `.nxt` blobs)
- 📝 **[Submit a Translation or Update (Issues)](https://github.com/TieruYT/NXTranslate-feed/issues/new/choose)**
- 🎮 **[NX Translate App & Studio](https://github.com/TieruYT/NXTranslate)**
- **[Import original ZIPs on PC](./IMPORT.md)** • 12 profiles, including Zelda 1.4.3, Bayonetta and Final Fantasy Pixel Remaster.

---

## Using on Nintendo Switch (Players)

1. Download the [latest NX Translate release](https://github.com/TieruYT/NXTranslate/releases/latest). Starting with 0.8.3, place just the NRO in `sdmc:/switch/`.
2. Version **0.9.6** includes **43 games**, including [seven Pokémon translations](./KATALOG.md#pokémon-na-nintendo-switch). Version 0.9.5 retains 38 games. Earlier clients use the 34-game `catalog.nxt`. Bravely Default II targets 1.0.0 with English selected. The House in Fata Morgana has no confirmed target version. For a single trial in 0.9.3 or later, press **A → X** on its cover.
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
4. Once verified, the maintainer signs an updated `catalog-v3.nxt` (Ed25519) locally and uploads the updated index and the changed `.nxt` blob to the `feed` release. Players on Switch immediately see the update under **`[ X ] Update all`**.

---

## Pending Packages (Outside Current `romfs`-only Feed)
These packages require multiple title IDs or additional formats.
- **Multi-ID / multi-region:** *Mario + Rabbids Kingdom Battle* (`pogo`), *Mario + Rabbids Sparks of Hope* (`pogo`), *Super Mario 3D All-Stars* (`Gracek`)
- **Require `exefs`/`.ips` or extra formats:** *Chrono Cross* (`talesofmaniac`), *Fire Emblem: Three Houses* (`Niux`), *Tales of Eternia Remastered* (`talesofmaniac`), *Tales of Graces f Remastered* (`talesofmaniac`), *Tales of Symphonia Remastered* (`talesofmaniac`), *Trails in the Sky 2nd Chapter* (`pogo`), *Unicorn Overlord* (`pogo`), *The Legend of Zelda: Tears of the Kingdom 1.4.2/1.4.3* (`pogo`)

---

## Security
- `catalog-v3.nxt` is signed with **Ed25519**; the private signing seed is kept strictly offline outside Git.
- Every file is verified against its **SHA-256** digest before activation in `atmosphere/contents/`.
- Existing user mods are never overwritten, and every installation can be rolled back cleanly.
