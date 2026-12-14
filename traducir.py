"""Generate a separate Spanish copy of JLRoman's ShowHide 1.0 on macOS."""
import hashlib
from pathlib import Path
import plistlib
import shutil
import sys
import tempfile

menus = {
    "About ShowHide": "Acerca de ShowHide",
    "Hide ShowHide": "Ocultar ShowHide",
    "Quit ShowHide": "Salir de ShowHide",
    "Hide Others": "Ocultar el resto",
    "Show All": "Mostrar todo",
    "Preferences…": "Preferencias…",
    "Services": "Servicios",
    "File": "Archivo",
    "Edit": "Edición",
    "Format": "Formato",
    "View": "Visualización",
    "Window": "Ventana",
    "Help": "Ayuda",
}
headings = {
    "Engineering:": "Desarrollo:",
    "Human Interface Design:": "Diseño de la interfaz:",
    "Testing:": "Pruebas:",
    "Documentation:": "Documentación:",
    "With special thanks to:": "Agradecimientos especiales:",
}
origin = Path(sys.argv[1] if len(sys.argv)>1 else "/Applications/ShowHide.app").resolve()
folder = Path(__file__).resolve().parent
target = folder / "ShowHide ES.app"
if target.exists() or target.is_symlink() or origin in folder.parents or folder == origin:
    sys.exit("Utiliza una carpeta nueva fuera de la aplicación.")
resources = Path("Contents/Resources")
english = origin / resources / "en.lproj"
info = Path("Contents/Info.plist")
if any(item.is_symlink() for item in origin.rglob("*")):
    sys.exit("Esta copia contiene enlaces inesperados.")
binary = origin / "Contents/MacOS/ShowHide"
if hashlib.sha256(binary.read_bytes()).hexdigest() != "ae9d0f7efa7835bd256ad9c381752daf097ba4741d240059451bc3e68fe68dba":
    sys.exit("El ejecutable difiere de la versión revisada.")
meta = plistlib.loads((origin / info).read_bytes())
data = (english / "MainMenu.nib").read_bytes()
if (meta.get("CFBundleIdentifier") != "JLRoman.ShowHide" or
    meta.get("CFBundleShortVersionString") != "1.0" or
    hashlib.sha256(data).hexdigest() != "bb19749707be40d2285f3e6c8a76ef4d13c4e4e0bb49c5ad857649c5d3627dd5"):
    sys.exit("Se necesita la versión compatible de ShowHide 1.0 de JLRoman.")
archive = plistlib.loads(data)
objects = archive["$objects"]
seen = set()
changes = []
size = len(objects)
for index, node in enumerate(objects[:size]):
    if not isinstance(node, dict):
        continue
    for field in ("NSTitle", "NSWindowTitle"):
        old = node.get(field)
        if not isinstance(old, plistlib.UID):
            continue
        label = objects[old.data]
        if isinstance(label, str) and label in menus:
            seen.add(label)
            changes.append((index, field, old))
            node[field] = plistlib.UID(len(objects))
            objects.append(menus[label])
if seen != set(menus):
    sys.exit("No se reconocen todos los menús.")
new = plistlib.dumps(archive, fmt=plistlib.FMT_BINARY, sort_keys=False)
check = plistlib.loads(new)
for index, field, old in changes:
    check["$objects"][index][field] = old
del check["$objects"][size:]
if check != plistlib.loads(data):
    sys.exit("La estructura de la interfaz ha cambiado.")
credits = (english / "Credits.rtf").read_bytes()
for old, label in headings.items():
    if old.encode() not in credits:
        sys.exit("No se reconocen los créditos originales.")
    escaped = "".join(c if c.isascii() else "\\'%02x" % ord(c) for c in label)
    credits = credits.replace(old.encode(), escaped.encode("ascii"))
with tempfile.TemporaryDirectory(dir=folder) as temp:
    app = Path(temp) / target.name
    shutil.copytree(origin, app, symlinks=True)
    locale = app / resources / "es.lproj"
    locale.mkdir()
    (locale / "MainMenu.nib").write_bytes(new)
    (locale / "Credits.rtf").write_bytes(credits)
    shutil.copyfile(english / "InfoPlist.strings", locale / "InfoPlist.strings")
    meta["CFBundleIdentifier"] = "org.kaoskinkae.ShowHideES"
    meta["CFBundleName"] = "ShowHide ES"
    meta["CFBundleDevelopmentRegion"] = "es"
    (app / info).write_bytes(plistlib.dumps(meta))
    # Restrict the localized copy to Spanish, leaving the original app intact.
    (app / resources / "en.lproj").rename(Path(temp) / "original-en.lproj")
    for item in [app, *app.rglob("*")]:
        item.chmod(0o755 if item.is_dir() or item.name == "ShowHide" else 0o644)
    app.rename(target)
print(len(changes), "títulos traducidos. Copia creada en", target)
