"""NX Translate 0.9.9: convert an original, known ZIP into a private SD package.
Python 3.11+. No network, external programs or dependencies.
"""
import argparse
import hashlib
import pathlib
import tempfile
import zipfile

# Original ZIP SHA-256 -> title ID, display name, author, source, release,
# game version, console root, file count, expected payload bytes.
PROFILES = {
    "cec61704dfb482462961050edb3b40492b7cfde838ac853169cb4029b00459ea": (
        '01004A4010FEA000',
        'Bayonetta 3',
        'Vetix (VetSpolszczenia / Grupa Vet)',
        'https://grajpopolsku.pl/forum/viewtopic.php?t=4915',
        'v1.0',
        '1.2.0',
        'Bayonetta3_PL_v1.0_Vetix/Spolszczenie_v1.0_Vetix/romfs/',
        4,
        374066688),
    "44807b29b0d2f40b45eb1f3d25b6b9ae1ac699434157ba316a0e1b1ff3d5ec6f": (
        '010076F0049A2000',
        'Bayonetta',
        'Vetix (VetSpolszczenia / Grupa Vet)',
        'https://grajpopolsku.pl/forum/viewtopic.php?t=4947',
        'v1.0',
        '1.1.0',
        'Konsola (Atmosphere)/atmosphere/contents/010076F0049A2000/romfs/',
        545,
        319174064),
    "9daeeb1f451715588092e86f2345b65e877d2e5110c35e91e897ef0af0128cfc": (
        '01007960049A0000',
        'Bayonetta 2',
        'Vetix (VetSpolszczenia / Grupa Vet)',
        'https://grajpopolsku.pl/forum/viewtopic.php?t=4946',
        'v1.0',
        '1.2.0',
        'Spolszczenie/romfs/',
        1,
        300992008),
    "36b290c1d88325eb4b08aa06bf659f3259e0bae22b438757ee6f2b066164ce77": (
        '010012101468C000',
        'Metroid Prime Remastered',
        'SianokosyNadBugiem',
        'https://gamebanana.com/mods/758656',
        'v1.0',
        '1.0.0',
        'PL_Mod/romfs/',
        3,
        159249024),
    "186055b4c027679b4566bb35126d12b984a25e0751ff932dc3bd06fd9e835a28": (
        '0100A6301214E000',
        'Fire Emblem Engage',
        'Vetix & Undertaker (VetSpolszczenia)',
        'https://vetspolszczenia.pl/projekt.html?id=fire-emblem-engage',
        'v1.0',
        '2.0.0',
        'Spolszczenie/romfs/',
        683,
        54406533),
    "f623896f4e8e02ac43bdfdf7c3de672acb4631b9602f4fa0ff1ab549effd1e77": (
        '01000EA014150000',
        'FINAL FANTASY (Pixel Remaster)',
        'Vetix (VetSpolszczenia)',
        'https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii',
        'v1.0',
        '1.2.0',
        'atmosphere/contents/01000EA014150000/romfs/',
        11,
        24745043),
    "897e13fc339e4aced3528b693610532e2be7d40e39c748b552eaa3a5de7da1ca": (
        '01006B7014156000',
        'FINAL FANTASY II (Pixel Remaster)',
        'Vetix (VetSpolszczenia)',
        'https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii',
        'v1.0',
        '1.2.0',
        'atmosphere/contents/01006B7014156000/romfs/',
        11,
        25734005),
    "a4faba7b9ebbe768ce8fce2dfc590433475ea93ad31966e9fc05abf111c0be23": (
        '01002E2014158000',
        'FINAL FANTASY III (Pixel Remaster)',
        'Vetix (VetSpolszczenia)',
        'https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii',
        'v1.0',
        '1.2.0',
        'atmosphere/contents/01002E2014158000/romfs/',
        11,
        26550470),
    "34c93c4a543eba1a5870ba4160f1937708902b67e6226ab853358059f5da2c4f": (
        '01004B301415A000',
        'FINAL FANTASY IV (Pixel Remaster)',
        'Vetix (VetSpolszczenia)',
        'https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii',
        'v1.0',
        '1.2.0',
        'atmosphere/contents/01004B301415A000/romfs/',
        11,
        28163792),
    "b556f4b27b895b1f6a8209cda0c8228311e76bbdd276a3ace0e641fe6d59b6ce": (
        '0100AA201415C000',
        'FINAL FANTASY V (Pixel Remaster)',
        'Vetix (VetSpolszczenia)',
        'https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii',
        'v1.0',
        '1.2.0',
        'atmosphere/contents/0100AA201415C000/romfs/',
        11,
        30418005),
    "fed6f2f84f128fcfe2050c50248076829cdbee098faa5b67ba744c1ee49e1906": (
        '0100AA001415E000',
        'FINAL FANTASY VI (Pixel Remaster)',
        'Vetix (VetSpolszczenia)',
        'https://vetspolszczenia.pl/projekt.html?id=final-fantasy-ii',
        'v1.0',
        '1.2.1',
        'atmosphere/contents/0100AA001415E000/romfs/',
        11,
        34539327),
    "5f3c817ec4e2be6429bfc5aad513c93d195004346375f7d744a6fce13bebc37a": (
        '0100F2C0115B6000',
        'The Legend of Zelda: Tears of the Kingdom',
        'pogo',
        'https://drive.google.com/drive/folders/1_RWpHVPf3gY0ZrVGkHQ36RmjSwAJgPzT?usp=sharing',
        '3.2',
        '1.4.3',
        'atmosphere/contents/0100F2C0115B6000/',
        6,
        12973545),
}

ZELDA = "0100F2C0115B6000"
ZELDA_HASH = "7bbfb944d8c93adda7d815c41ede74a09a93b1ae0f6cf66809c163abf6aa6879"


def convert(src, output):
    with src.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest not in PROFILES:
            raise ValueError(f"Nieznana wersja ZIP / Unknown ZIP: {src.name}")
        title, game, author, url, release, version, prefix, count, size = PROFILES[digest]
        special = title == ZELDA
        root = f"switch/NXTranslate/special/{title}/data/" if special else f"switch/NXTranslate/inbox/{title}/"
        output.mkdir(parents=True, exist_ok=True)
        target = output / f"NX-{title}-{version}"
        if target.exists():
            raise FileExistsError(target)
        stream.seek(0)
        with tempfile.TemporaryDirectory(dir=output) as temp, zipfile.ZipFile(stream) as archive:
            sd = pathlib.Path(temp) / "sd"
            base = sd / root
            records = {}
            total = 0
            for info in archive.infolist():
                if info.is_dir() or not info.filename.startswith(prefix):
                    continue
                name = info.filename[len(prefix):]
                if any(not p or p.startswith(".") or any(c in p for c in "\\:\t\r\n")
                       for p in name.split("/")) or name in records:
                    raise ValueError(name)
                path = (base if special else base / "romfs") / name
                path.parent.mkdir(parents=True, exist_ok=True)
                h = hashlib.sha256()
                with archive.open(info) as inp, path.open("xb") as out:
                    while block := inp.read(262144):
                        h.update(block)
                        out.write(block)
                        total += len(block)
                records[name] = (h.hexdigest(), info.file_size)
            if len(records) != count or total != size:
                raise ValueError("Niepełna paczka / Incomplete package")
            if special:
                raw = "".join(f"{h}  {n}\n" for n, (h, _) in sorted(records.items()))
                if hashlib.sha256(raw.encode()).hexdigest() != ZELDA_HASH:
                    raise ValueError("Inny loader / Unexpected loader")
                (base / "nx-owner.txt").write_bytes(f"{title} {ZELDA_HASH}\n".encode())
            else:
                lines = ["NXT-ROMFS-1", title, author, release, version, "pl", url,
                         digest, str(count), str(total)]
                lines.extend(f"{h}\t{length}\t{n}" for n, (h, length) in records.items())
                (base / "nxt.txt").write_bytes(("\n".join(lines) + "\n").encode())
            if target.exists():
                raise FileExistsError(target)
            sd.rename(target)
    return f"{game} ({version}) → {target}"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("archive", nargs="*", type=pathlib.Path)
    cli.add_argument("-o", type=pathlib.Path, default=pathlib.Path("NX-SD"))
    args = cli.parse_args()
    if args.archive:
        for path in args.archive:
            print(convert(path, args.o))
    else:
        from tkinter import Tk, filedialog, messagebox
        Tk().withdraw()
        paths = filedialog.askopenfilenames(title="Oryginalne ZIP-y / Original ZIPs",
                                           filetypes=[("ZIP", "*.zip")])
        if paths and (folder := filedialog.askdirectory(title="Folder wynikowy / Output folder")):
            for path in paths:
                try:
                    result = convert(pathlib.Path(path), pathlib.Path(folder))
                except (ValueError, OSError, zipfile.BadZipFile) as exc:
                    messagebox.showerror("NX Translate", str(exc))
                else:
                    messagebox.showinfo("NX Translate", result)
