"""Explicit, content-addressed Studio file versions for Windows and macOS. No network."""
import argparse, hashlib, json, os, re, stat, sys, tempfile, uuid, zlib
from pathlib import Path
from contextlib import contextmanager
if os.name == "nt":
    import msvcrt
else:
    import fcntl

BASE = Path(__file__).resolve().parent / "vault"
LIMIT = 32 << 20
TEXT = set("css scss sass less html htm vue svelte astro ts tsx js jsx cjs mjs md mdx svg json yaml yml toml xml axaml xaml qml glsl hlsl wgsl vert frag swift kt kts java dart rs c cc h hpp cpp cs go py rb php webmanifest twig sh sql gd wxml wxss lock gradle".split())
MEDIA = set("png webp jpg jpeg gif avif ico otf ttf woff woff2 glb".split())
BLOCK = re.compile(r"(?i)(?:^|[.\\/_-])(?:\.?env|auth|cookies?|secrets?|sessions?|backups?|credentials?|logs?|tokens?|keys?|passwords?|chats?|messages|\.?ssh|private|history|sqlite3?|node_modules|vault)(?:[.\\/_-]|$)")
LEAK = re.compile(r"""(?ix)
  -----BEGIN\s[\w ]*PRIVATE\sKEY | \b(?:AKIA[A-Z0-9]{16}|gh[pousr]_\w{20,}|github_pat_\w{20,}|sk-[\w-]{12,})
  | \bBearer\s+[\w./+=-]{8,} | ://[^/\s:]+:[^\s/]+@
  | \b(?:passw(?:or)?d|credential|(?:api|access|private)[_-]?key|(?:access|refresh|auth)[_-]?token|token|secret|client[_-]?secret)["']?\s*[:=]\s*["']?[^\s"'{}]{3,}
""")

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def inspect(p):
    try:
        s = p.lstat()
    except FileNotFoundError:
        return None
    require(not stat.S_ISLNK(s.st_mode) and not (getattr(s, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT), "Ссылка или junction")
    if not stat.S_ISDIR(s.st_mode):
        require(stat.S_ISREG(s.st_mode) and s.st_nlink == 1, "Особый файл или hardlink")
    return s

def checked(root, name):
    name = name.replace("\\", "/")
    parts = name.split("/")
    require(not BLOCK.search(name) and "." in parts[-1], "Закрытый путь или формат")
    p = root
    for part in parts:
        require(part and not part.startswith(".") and not part.endswith((" ", "."))
                and ":" not in part and not re.fullmatch(r"(?i)(?:nul|aux|con|prn|com[0-9]|lpt[0-9])(?:\..*)?", part) and not re.search(r'[<>|?*"\x00-\x1f]',part) and "~" not in part, "Недопустимый путь")
        p /= part
        inspect(p)
    require(p.suffix[1:].lower() in TEXT | MEDIA, "Закрытый формат")
    require(not p.resolve().is_relative_to(BASE.parent), "Хранилище закрыто")
    require(p.resolve().is_relative_to(root), "За пределами проекта")
    return p

def read(p, suffix):
    s = inspect(p)
    if s is None:
        return None
    require(s.st_size <= LIMIT and stat.S_ISREG(s.st_mode), "Предел 32 МиБ, только файлы")
    raw = p.read_bytes()
    if suffix.lower()[1:] in TEXT:
        require(b"\0" not in raw and not LEAK.search(raw.decode("utf-8-sig")), "Закрытое содержимое")
    else:
        require(raw.startswith((b"\x89PNG\r\n", b"\xff\xd8\xff", b"GIF8", b"OTTO", b"\0\1\0\0", b"wOFF", b"wOF2", b"glTF", b"\0\0\1\0"))
                or raw[8:12] in (b"WEBP", b"ftyp"), "Неизвестный медиаформат")
    return raw

def put(p, raw):
    with tempfile.NamedTemporaryFile(dir=p.parent, delete=False) as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, p)

def unpack(folder, key):
    if key is None:
        return None
    require(re.fullmatch("[0-9a-f]{64}", key), "Ошибка ключа")
    src = folder / key
    require(inspect(src), "Копия недоступна")
    decoder = zlib.decompressobj()
    data = decoder.decompress(src.read_bytes(), LIMIT+1)
    require(decoder.eof and digest(data)==key, "Повреждён архив")
    return data

def fingerprint(p, folder=None):
    raw = read(p, p.suffix)
    if raw is None:
        return None
    key = digest(raw)
    if folder:
        if not inspect(folder / key):
            put(folder / key, zlib.compress(raw))
        unpack(folder, key)
    return key

@contextmanager
def lock(folder):
    for item in [BASE, folder]:
        inspect(item)
        item.mkdir(mode=0o700,exist_ok=True)
    for item in ("lock", "index.json"):
        inspect(folder / item)
    with (folder / "lock").open("a+b") as f:
        f.seek(0)
        if os.name == "nt":
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield folder / "index.json"

def replace_file(path, old, new):
    # Windows rename fails if the destination exists. Keep contested bytes intact.
    path.parent.mkdir(exist_ok=True, parents=True)
    previous = path.with_name(".studio-" + uuid.uuid4().hex + ".bak")
    staged = previous.with_suffix(".tmp")
    if old is not None:
        with staged.open("xb") as f:
            f.write(old)
            f.flush()
            os.fsync(f.fileno())
    if new is not None:
        path.rename(previous)
    try:
        if new is not None:
            require(read(previous, path.suffix)==new, "Параллельная правка")
        if old is not None:
            if os.name == "nt":
                staged.rename(path)
            else:
                os.link(staged, path)
                staged.unlink()
        require(read(path, path.suffix)==old, "Проверка после записи не прошла")
    except Exception:
        if previous.exists() and not path.exists():
            if os.name == "nt":
                previous.rename(path)
            else:
                os.link(previous, path)
                previous.unlink()
        raise
    if new is not None:
        # Only our verified temporary backup; the compressed postimage stays in vault.
        require(read(previous, path.suffix)==new, "Сохранена спорная копия .studio-*.bak")
        previous.unlink()

def main(argv):
    a = argparse.ArgumentParser()
    a.add_argument("action", choices=("before","add","after","status","restore","recover"))
    a.add_argument("files", nargs="*")
    a.add_argument("--id")
    a.add_argument("--apply", action="store_true")
    args = a.parse_args(argv)
    action = args.action
    root = Path.cwd().resolve(strict=True)
    require(root.parent!=root, "Выберите каталог проекта")
    require(bool(args.files)==(action in ("before","add","recover")), "Для before/add/recover нужен явный список файлов")
    require((args.id is not None)==(action=="recover"), "--id обязателен только для recover")
    require(not args.apply or action=="restore", "--apply только для restore")
    folder = BASE / digest(os.path.normcase(str(root)).encode())
    with lock(folder) as idx:
        state = json.loads(idx.read_text("utf-8")) if idx.exists() else {"stack":[], "archived":[]}
        def save():
            put(idx, json.dumps(state, separators=(",",":")).encode())
        stack = state["stack"]
        current = stack[-1] if stack else None
        phase = current["phase"] if current else "empty"
        if action=="recover":
            # Return a copy of a former postimage outside the project. Never overwrite files.
            require(re.fullmatch("[0-9a-f]{32}",args.id), "Неверный id")
            entry = next((r for r in state["archived"] if r["id"]==args.id),None)
            require(entry, "В архиве нет этого отката")
            requested = {}
            for name in args.files:
                name = name.replace(chr(92),"/")
                checked(root, name)
                key = entry["after"].get(name)
                require(key, "Нет такой версии файла")
                unpack(folder, key)
                requested[name] = key
            target = folder / ("recovered-"+uuid.uuid4().hex)
            target.mkdir()
            for name,key in requested.items():
                dest = target / name
                dest.parent.mkdir(exist_ok=True,parents=True)
                with dest.open("xb") as out:
                    out.write(unpack(folder,key))
                require(fingerprint(dest)==key, "Проверка копии не прошла")
            print(str(target))
            return
        if action=="status":
            print(json.dumps({"phase":phase, "depth":len(stack), "lastRestored":state["archived"][-1]["id"] if state["archived"] else None, "vault":str(folder), "id":current and current["id"], "files":list(current["before"]) if current else []}, ensure_ascii=False))
            return
        if action in ("before","add"):
            if action=="before":
                require(phase in ("empty","ready"), "Незавершённая операция")
                current = {"id":uuid.uuid4().hex, "phase":"open", "before":{}}
                stack.append(current)
            require(current and current["phase"]=="open", "Нет открытого снимка")
            prior = current["before"]
            seen = {name.casefold() for name in prior}
            for name in args.files:
                name = name.replace("\\","/")
                p = checked(root, name)
                require(name.casefold() not in seen, "Повтор пути")
                seen.add(name.casefold())
                prior[name] = fingerprint(p, folder)
            save()
            print(current["id"], "open", len(prior))
            return
        require(current, "История пуста")
        prior = current["before"]
        paths = {name:checked(root, name) for name in prior}
        if action=="after":
            require(phase=="open", "Нет открытого снимка")
            after = {name:fingerprint(p, folder) for name,p in paths.items()}
            current["after"] = {n:h for n,h in after.items() if prior[n]!=h}
            current["before"] = {n:prior[n] for n in current["after"]}
            current["phase"]="ready"
            if not current["after"]:
                stack.pop()
            save()
            print(current["id"], "changed", len(current["after"]))
            return
        require(phase in ("ready","restoring"), "Сначала проверьте изменения и завершите after")
        pending = []
        for name, p in paths.items():
            post = current["after"][name]
            unpack(folder, prior[name])
            unpack(folder, post)
            actual = fingerprint(p)
            if phase=="restoring" and actual==prior[name]:
                continue
            require(actual==post, f"Конфликт {name}. Правки сохранены.")
            pending.append(name)
        print(current["id"], "plan", json.dumps(pending, ensure_ascii=False))
        if not args.apply:
            return
        current["phase"]="restoring"
        save()
        for name in pending:
            p = checked(root, name)
            post = current["after"][name]
            require(fingerprint(p)==post, f"Конфликт {name}")
            replace_file(p, unpack(folder, prior[name]), unpack(folder, post))
        for name in paths:
            require(fingerprint(checked(root, name))==prior[name], "Повторная проверка не прошла")
        current["phase"]="restored"
        state["archived"].append(stack.pop())
        save()
        print("restored", current["id"])

if __name__=="__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        main(sys.argv[1:])
    except (ValueError, OSError, KeyError, TypeError, zlib.error) as e:
        print(str(e) if type(e) is ValueError else "Операция остановлена: "+type(e).__name__, file=sys.stderr)
        sys.exit(2)
