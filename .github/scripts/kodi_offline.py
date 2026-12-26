"""Scarica le dipendenze dal mirror Kodi e crea <output>/<piattaforma>/index.html + zip numerati.

Uso: python3 kodi_offline.py <output>
"""
import gzip
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from urllib.request import Request, urlopen

OUTPUT = Path(sys.argv[1])
MIRROR = "https://mirrors.mit.edu/kodi/addons/omega/"

# Le dipendenze di questi add-on vengono aggiunte e ordinate da sole
ADDONS = """
resource.language.it_it script.module.certifi script.module.chardet script.module.idna
script.module.urllib3 script.module.requests script.module.soupsieve script.module.beautifulsoup4
script.module.kodi-six script.module.six script.module.dateutil script.module.pytz
script.module.pyxbmct inputstream.adaptive inputstream.ffmpegdirect plugin.video.youtube
""".split()

# cartella vista in Kodi -> piattaforma sul mirror
PLATFORMS = {
    "Android_32bit_Firestick_TV_Box": "android-armv7",
    "Android_64bit": "android-aarch64",
    "Windows_64bit": "windows-x86_64",
    "macOS_ARM": "osx-arm64",
    "macOS_Intel": "osx-x86_64",
}


def download(path):
    url = MIRROR + path.replace("+", "%2B")
    with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as resp:
        return resp.read()


def zip_path(addon):
    default = f"{addon.get('id')}/{addon.get('id')}-{addon.get('version')}.zip"
    return addon.findtext("extension/path") or default


def version_key(addon):
    return [int(n) for n in re.findall(r"\d+", addon.get("version"))]


def install_order(addons):
    """Ogni dipendenza prima di chi la richiede."""
    order = []

    def visit(name, parents=()):
        if name in order or name in parents:
            return
        if name not in addons:
            if name in ADDONS:
                sys.exit(f"::error::{name} non trovato sul mirror")
            print(f"::warning::{parents[-1]} richiede {name}, assente dal mirror")
            return
        for dep in addons[name].findall("requires/import"):
            # xbmc.* e kodi.* sono già dentro Kodi
            if dep.get("optional") != "true" and not dep.get("addon").startswith(("xbmc.", "kodi.")):
                visit(dep.get("addon"), (*parents, name))
        order.append(name)

    for name in ADDONS:
        visit(name)
    return order


def write_index(folder, names):
    # Kodi mostra la voce solo se link e testo sono identici e c'è altro testo dopo </a>
    links = "".join(f'<a href="{n}">{n}</a> -<br>\n' for n in names)
    (folder / "index.html").write_text(f"<html><body>\n{links}</body></html>\n")


catalog = ET.fromstring(gzip.decompress(download("addons.xml.gz"))).findall("addon")
cache = {}
for label, platform in PLATFORMS.items():
    # I binari stanno in cartelle "nome+piattaforma": tengo solo quelle giuste
    usable = [a for a in catalog if zip_path(a).split("/")[0] in
              (a.get("id"), f"{a.get('id')}+{platform}")]
    addons = {a.get("id"): a for a in sorted(usable, key=version_key)}  # vince la più recente

    folder = OUTPUT / label
    folder.mkdir(parents=True, exist_ok=True)
    names = []
    for number, addon_id in enumerate(install_order(addons), 1):
        path = zip_path(addons[addon_id])
        if path not in cache:
            cache[path] = download(path)
        # niente "+" nel nome: Kodi lo legge come spazio
        name = f"{number:02d}_{path.split('/')[-1]}".replace("+", "_")
        (folder / name).write_bytes(cache[path])
        if zipfile.ZipFile(folder / name).testzip():
            sys.exit(f"::error::{name} corrotto")
        names.append(name)
    write_index(folder, names)
    print(label, *names, sep="\n  ")

write_index(OUTPUT, [f"{label}/" for label in PLATFORMS])
