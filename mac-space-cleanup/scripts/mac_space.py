#!/usr/bin/env python3
"""Review and selectively reclaim cold, disposable caches on macOS. Python 3.9+."""

import argparse
import ctypes
import fcntl
import hashlib
import json
import os
import posixpath
import pwd
import re
import secrets
import shutil
import stat
import subprocess
import sys
import time
import unicodedata
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass
from pathlib import Path

DAY = 86_400_000_000_000
DIR = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
UNSAFE_FLAGS = (0x40000000 | stat.UF_IMMUTABLE | stat.UF_APPEND |
                stat.SF_IMMUTABLE | stat.SF_APPEND | 0x10)  # Includes SF_DATALESS.
HOLD = ".mac-space-hold-"
MAX_ENTRIES = 250_000

# Restrict discovery to these locations. A path from output, argv or a plan
# is never accepted as a file operation.
APPS = {
    "Code": r"code|visual studio code|vscode",
    "Code - Insiders": r"code|visual studio code|vscode",
    "Devin": r"devin|windsurf",
    "Antigravity": r"antigravity",
    "Slack": r"slack",
    "Discord": r"discord",
    "Claude": r"claude",
    "Spotify": r"spotify",
}
TOOLS = {
    "gradle": r"javaw?|gradle[w]?|gradledaemon|kotlin[a-z]*|studio|android studio|idea|intellij|ninja|cmake",
    "npm": r"npm|npx|npm-cli|npx-cli|node-gyp|corepack",
    "pnpm": r"pnpm|pnpx|corepack",
    "pip": r"pip[0-9.]*|pipx|uv[x]?|poetry|pdm",
    "go": r"go|gofmt|gopls|goland|go[0-9.]+",
}
# Versioned stores, developer tools, downloads and offline content are never
# action targets. Volumes and reports can overlap, so do not sum this column.
INVENTORY = {
    "uv (managed environments and archives)": ".cache/uv",
    "Deno runtime cache": "Library/Caches/deno",
    "pnpm store": "Library/pnpm/store",
    "Gradle dependencies": ".gradle/caches/modules-2",
    "Gradle distributions": ".gradle/wrapper/dists",
    "Homebrew downloads": "Library/Caches/Homebrew/downloads",
    "Playwright browsers": "Library/Caches/ms-playwright",
    "Puppeteer browsers": ".cache/puppeteer",
    "Machine learning models": ".cache/huggingface",
    "Android SDK": "Library/Android/sdk",
    "Android virtual devices": ".android/avd",
    "Apple simulator data": "Library/Developer/CoreSimulator/Devices",
    "Xcode DerivedData": "Library/Developer/Xcode/DerivedData",
    "Xcode archives": "Library/Developer/Xcode/Archives",
    "Cargo registry": ".cargo/registry",
    "Ruby gems": ".gem",
    "CocoaPods downloads": "Library/Caches/CocoaPods",
    "Go dependencies": "go/pkg/mod",
    "Swift package cache": "Library/Caches/org.swift.swiftpm",
}


class Skip(Exception):
    """Ineligible, inaccessible or changed. Messages must be safe to print."""


class Blind(Exception):
    """Process visibility is untrustworthy. Stop the whole run."""


class Stop(Exception):
    """Unexpected failure after staging. Never try another candidate."""


@dataclass(frozen=True)
class Cache:
    rel: str
    family: str
    kind: str
    days: int = 14


def check_node(s, dev):
    if (s.st_dev != dev or s.st_uid != os.getuid() or s.st_flags & UNSAFE_FLAGS
            or s.st_mode & (stat.S_ISUID | stat.S_ISGID)
            or (not stat.S_ISLNK(s.st_mode) and s.st_mode & 0o022)):
        raise Skip("ownership, permissions, volume or file flags")


@contextmanager
def open_dir(home, rel=""):
    """Walk beneath the real account home without dereferencing any link."""
    fd = os.open(home, DIR)
    try:
        dev = os.fstat(fd).st_dev
        check_node(os.fstat(fd), dev)
        for part in Path(rel).parts:
            if part in ("", ".", "..", "/"):
                raise Skip("invalid component")
            nxt = os.open(part, DIR, dir_fd=fd)
            os.close(fd)
            fd = nxt
            check_node(os.fstat(fd), dev)
        yield fd
    finally:
        os.close(fd)


def discover(home, issues):
    def names(rel):
        try:
            with open_dir(home, rel) as fd:
                result = sorted(os.listdir(fd))
            if any(x.startswith(HOLD) for x in result):
                issues.append({"path": rel, "reason": "previous hold needs manual review"})
                return []
            return result
        except FileNotFoundError:
            return []
        except (OSError, Skip):
            issues.append({"path": rel, "reason": "unsafe or inaccessible parent"})
            return []

    def exact(parent, targets, family, kind, days=14):
        exists = set(names(parent))
        for name in targets:
            if name in exists:
                yield Cache(parent + "/" + name, family, kind, days)

    base = ".gradle/caches"
    for version in names(base):
        if re.fullmatch(r"\d+(?:\.\d+){1,3}", version):
            yield from exact(base + "/" + version, ["transforms"], "gradle", "transforms")
        elif version == "build-cache-1":
            yield Cache(base + "/" + version, "gradle", "build")
    yield from exact(".npm", ["_cacache"], "npm", "npm")
    for key in names(".npm/_npx"):
        if re.fullmatch("[0-9a-f]{16}", key):
            yield Cache(".npm/_npx/" + key, "npm", "npx", 30)
    base = "Library/Caches/pnpm"
    for version in names(base):
        if re.fullmatch(r"v\d{1,3}", version):
            roots = [base + "/" + version + "/" + name for name in ("metadata", "metadata-full")]
        elif re.fullmatch(r"metadata-v\d+(?:\.\d+)*", version):
            roots = [base + "/" + version]
        else:
            continue
        for parent in roots:
            yield from exact(parent, ["registry.npmjs.org", "https%3A+registry.npmjs.org"],
                             "pnpm", "metadata")
    for parent in ("Library/Caches/pip", ".cache/pip"):
        yield from exact(parent, ["http", "http-v2"], "pip", "http", 30)
    yield from exact("Library/Caches", ["go-build"], "go", "go")
    yield from exact("Library/Caches/com.spotify.client/Browser", ["Cache"], "Spotify", "web")
    for app in APPS:
        if app == "Spotify":
            continue
        parent = "Library/Application Support/" + app
        yield from exact(parent, ["Cache", "Cache.noindex", "Code Cache", "GPUCache"], app, "web")
        for key in names(parent + "/CachedData"):
            if re.fullmatch("[0-9a-f]{40,64}", key):
                yield Cache(parent + "/CachedData/" + key, app, "web")


def normalized(value):
    return unicodedata.normalize("NFD", value).casefold()


def command(argv, timeout=25):
    try:
        proc = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True,
                              env={"PATH": "/usr/bin:/bin:/usr/sbin", "LC_ALL": "C"},
                              timeout=timeout, check=True)
    except (OSError, subprocess.SubprocessError):
        raise Blind("system inspection failed or timed out") from None
    if proc.stderr.strip() or not proc.stdout:
        raise Blind("system inspection returned a warning or no data")
    return proc.stdout


@dataclass
class Activity:
    identities: set
    paths: set
    commands: str

    def guard(self, home, cache, *extra):
        family = (TOOLS if cache.family in TOOLS else APPS)[cache.family]
        if re.search(r"(?<![a-z0-9_.-])(?:" + family + r")(?![a-z0-9_])", self.commands):
            raise Skip("related process is running")
        for rel in (cache.rel,) + extra:
            full = normalized(str(home / rel))
            # Include relative invocations as well as arguments with absolute paths.
            if normalized(rel) in self.commands or full in self.commands:
                raise Skip("referenced by a running command")
            if any(path == full or path.startswith(full + "/") for path in self.paths):
                raise Skip("open file or working directory")


def activity():
    # NUL separators keep spaces and line breaks in names from splitting records.
    # Device+inode covers alternate paths, case variants, cwd and mapped files.
    raw = command(["/usr/sbin/lsof", "-nP", "-F0pfinDt"])
    if not raw.endswith(b"\0\n"):
        raise Blind("truncated open-file inspection")
    identities, paths = set(), set()
    own_cwd = False
    here = os.stat(".")
    pid = None
    for record in raw[:-2].split(b"\0\n"):
        fields = {x[:1]: x[1:] for x in record.split(b"\0") if x}
        if b"p" in fields:
            pid = fields[b"p"]
            if not pid.isdigit():
                raise Blind("invalid process record")
            continue
        if not pid or b"f" not in fields or not fields.get(b"t"):
            raise Blind("macOS could not identify every open file. Wait for disk activity to settle before a new scan.")
        if fields[b"t"] not in (b"DIR", b"REG", b"LINK"):
            continue
        try:
            item = (int(fields[b"D"], 16), int(fields[b"i"]))
            path = normalized(os.fsdecode(fields[b"n"]))
        except (KeyError, ValueError):
            raise Blind("incomplete open-file identity") from None
        if (pid == str(os.getpid()).encode() and fields[b"f"] == b"cwd"
                and item == (here.st_dev, here.st_ino)):
            own_cwd = True
        identities.add(item)
        paths.add(path)
    ps = command(["/bin/ps", "-axww", "-o", "pid=,comm=,command="])
    if not own_cwd or not re.search(rb"(?m)^\s*%d\s+" % os.getpid(), ps):
        raise Blind("could not verify process visibility")
    return Activity(identities, paths, normalized(os.fsdecode(ps)))


def layout(kind, rel, mode):
    """Reject surprises rather than infer disposability from a folder name alone."""
    name = posixpath.basename(rel)
    parts = rel.split("/")
    top = parts[0]
    directory = stat.S_ISDIR(mode)
    if (name.casefold() in {".git", ".hg", ".svn", ".env", ".ssh", ".npmrc", "lock",
                            ".aws", ".gnupg", ".netrc", "credentials", ".pypirc", "id_rsa", "id_ed25519",
                            "singletonlock", "singletoncookie", "singletonsocket"}
            or name.casefold().startswith((".env.", ".env-", ".env_"))
            or name.casefold().endswith((".lock", ".lck", ".pid", ".pem", ".key", ".p12",
                                         ".sqlite", ".sqlite3", ".db", ".kdbx", ".mobileprovision"))
            or name.startswith(HOLD) or any(ord(x) < 32 for x in name)):
        raise Skip("lock, private data or unexpected entry")
    if kind == "web":
        if directory:
            ok = name in {"chrome", "Cache_Data", "No_Vary_Search", "js", "wasm",
                          "index-dir", "electron-preload"}
        else:
            ok = re.fullmatch(r"index|the-real-index|data_[0-3]|f_[0-9a-f]{6}|[0-9a-f]{16}_[01s]|"
                              r"journal\.baj|snapshot\.baf|[A-F0-9]{64}-[A-F0-9]{64}\.cache", name)
    elif kind == "npx":
        ok = (top == "node_modules" and (len(parts) > 2 or directory or name == ".package-lock.json")
              or rel in {"package.json", "package-lock.json"} and stat.S_ISREG(mode))
    elif kind == "transforms":
        ok = re.fullmatch("[0-9a-f]{32}", top) and (
            len(parts) == 1 and directory
            or len(parts) == 2 and name in {"metadata.bin", "results.bin"} and stat.S_ISREG(mode)
            or len(parts) >= 2 and parts[1] == "transformed" and (directory or len(parts) > 2))
    elif kind == "build":
        ok = not directory and re.fullmatch("[0-9a-f]{32}", rel)
    elif kind == "npm":
        if directory:
            ok = re.fullmatch(r"tmp|content-v2|(?:content-v2/sha512|index-v5)(?:/[0-9a-f]{2}){0,2}", rel)
        else:
            ok = re.fullmatch(r"content-v2/sha512/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{124}|"
                              r"index-v5/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{60}", rel)
    elif kind == "metadata":
        ok = (len(parts) <= 2 and
              (directory and name.startswith("@") or not directory and name.endswith(".json")))
    elif kind == "http":
        ok = re.fullmatch("[0-9a-f]" if directory else r"[0-9a-f]{56}(?:\.body)?", name)
    elif kind == "go":
        ok = (directory and re.fullmatch("[0-9a-f]{2}", rel) or not directory
              and (rel in {"README", "trim.txt"} or re.fullmatch("[0-9a-f]{2}/[0-9a-f]{64}-[ad]", rel)))
    else:
        ok = False
    if not ok:
        raise Skip("unrecognized cache layout")


def signature(s):
    # Directory reads can update atime. Only file access is meaningful here.
    return (s.st_dev, s.st_ino, s.st_mode, s.st_uid, s.st_flags, s.st_nlink,
            s.st_size, s.st_mtime_ns, s.st_atime_ns if stat.S_ISREG(s.st_mode) else 0,
            s.st_ctime_ns)


@dataclass
class Tree:
    nodes: dict
    size: int = 0

    def token(self, cache):
        digest = hashlib.sha256(cache.rel.encode())
        for key, value in self.nodes.items():
            digest.update(repr((key, value)).encode("ascii", "backslashreplace"))
        return digest.hexdigest()[:24]

    def idle(self, live):
        if any(sig[:2] in live.identities for sig in self.nodes.values()):
            raise Skip("open object, alias or working directory")


def snapshot(parent, leaf, cache, now, staged=False):
    """Only inspect metadata. Every descendant must be old and recognizable."""
    tree = Tree({})
    dev = os.fstat(parent).st_dev
    cutoff = now - cache.days * DAY
    links = {}

    def visit(fd, name, rel):
        s = os.stat(name, dir_fd=fd, follow_symlinks=False)
        check_node(s, dev)
        if len(tree.nodes) >= MAX_ENTRIES or rel.count("/") > 64:
            raise Skip("inspection limit reached")
        isdir = stat.S_ISDIR(s.st_mode)
        if not rel and not isdir:
            raise Skip("unexpected cache root")
        if max(s.st_mtime_ns, s.st_ctime_ns if rel or not staged else 0,
               s.st_atime_ns if stat.S_ISREG(s.st_mode) else 0) >= cutoff:
            raise Skip("recent change or access")
        if rel:
            layout(cache.kind, rel, s.st_mode)
        tree.nodes[rel] = signature(s)
        if isdir:
            child = os.open(name, DIR, dir_fd=fd)
            try:
                if signature(os.fstat(child)) != signature(s):
                    raise Skip("directory changed during inspection")
                for sub in sorted(os.listdir(child)):
                    visit(child, sub, posixpath.join(rel, sub))
                if signature(os.fstat(child)) != signature(s):
                    raise Skip("directory changed during inspection")
            finally:
                os.close(child)
        elif s.st_nlink != 1:
            raise Skip("shared file")
        elif stat.S_ISREG(s.st_mode):
            tree.size += s.st_blocks * 512
        elif (cache.kind == "npx" and stat.S_ISLNK(s.st_mode)
              and posixpath.basename(posixpath.dirname(rel)) == ".bin"):
            # Only npm's internal launch links are permitted. Never follow them.
            target = os.readlink(name, dir_fd=fd)
            if not re.fullmatch(r"\.\./(?:@?[\w.-]+/)*[\w.-]+", target) or ".." in target[3:].split("/"):
                raise Skip("unrecognized npm link")
            links[rel] = posixpath.normpath(posixpath.join(posixpath.dirname(rel), target))
        else:
            raise Skip("link or special file")

    visit(parent, leaf, "")
    if cache.kind == "npx":
        if not {"node_modules", "package.json", "package-lock.json"} <= tree.nodes.keys():
            raise Skip("incomplete npm installation")
        for target in links.values():
            if not target.startswith("node_modules/") or target not in tree.nodes or not stat.S_ISREG(tree.nodes[target][2]):
                raise Skip("npm link does not point to a local regular file")
    if not tree.size:
        raise Skip("empty or no allocated files")
    return tree


def relocate(parent, old, new):
    # Darwin renameatx_np with RENAME_EXCL. Never clobber an existing directory,
    # including an empty replacement created by an app during the operation.
    rename = ctypes.CDLL(None, use_errno=True).renameatx_np
    rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
    rename.restype = ctypes.c_int
    if rename(parent, os.fsencode(old), parent, os.fsencode(new), 0x4) != 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))


def matches(parent, name, expected, changed_directory=False):
    s = os.stat(name, dir_fd=parent, follow_symlinks=False)
    current = signature(s)
    if changed_directory:
        current, expected = current[:5], expected[:5]
    if current != expected:
        raise Skip("entry changed")


def check_siblings(parent, leaf, hold=None):
    """Account for locks kept outside the cache itself, including Chromium profiles."""
    locks = {"lock", ".lock", "singletonlock", "singletoncookie", "singletonsocket"}
    for suffix in (".lock", ".lck", ".pid"):
        locks.update({leaf.casefold() + suffix, "." + leaf.casefold() + suffix})
    for item in os.listdir(parent):
        if item.casefold() in locks or (item.startswith(HOLD) and item != hold):
            raise Skip("sibling lock or pending recovery")
        if hold and item.casefold() == leaf.casefold():
            raise Skip("cache recreated")


def check_references(home, cache):
    """A normally disposable npx install can be a user's persistent launcher."""
    if cache.kind != "npx":
        return
    needle = normalized(str(home / cache.rel))
    if needle in normalized(os.environ.get("PATH", "")):
        raise Skip("install referenced by PATH")
    for folder in ("bin", ".local/bin", ".npm-global/bin", "Library/pnpm"):
        check_launchers(home, folder, needle)


def check_launchers(home, folder, needle):
    # A missing bin directory is normal. A disappearing entry mid-read is not.
    with ExitStack() as stack:
        try:
            fd = stack.enter_context(open_dir(home, folder))
        except FileNotFoundError:
            return
        for name in os.listdir(fd):
            s = os.stat(name, dir_fd=fd, follow_symlinks=False)
            if stat.S_ISLNK(s.st_mode):
                target = os.readlink(name, dir_fd=fd)
                dest = normalized(os.path.normpath(home / folder / target))
                if dest == needle or dest.startswith(needle + "/"):
                    raise Skip("linked user command")


def discard(parent, leaf, tree):
    # Never use a wildcard or a recursive deletion API. Remove only the
    # fingerprinted entries, checking the pinned directory and each leaf.
    def remove(fd, name, rel):
        sig = tree.nodes[rel]
        matches(fd, name, sig)
        if stat.S_ISDIR(sig[2]):
            child = os.open(name, DIR, dir_fd=fd)
            try:
                if signature(os.fstat(child)) != sig:
                    raise Skip("directory replaced")
                for item in os.listdir(child):
                    key = posixpath.join(rel, item)
                    if key not in tree.nodes:
                        raise Skip("new entry encountered")
                    remove(child, item, key)
            finally:
                os.close(child)
            matches(fd, name, sig, changed_directory=True)
            os.rmdir(name, dir_fd=fd)
        elif stat.S_ISREG(sig[2]):
            handle = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_EXLOCK,
                             dir_fd=fd)
            try:
                if signature(os.fstat(handle)) != sig:
                    raise Skip("file changed or locked")
                matches(fd, name, sig)
                os.unlink(name, dir_fd=fd)
            finally:
                os.close(handle)
        else:  # The only possible non-regular leaf is a verified .bin link.
            os.unlink(name, dir_fd=fd)
    remove(parent, leaf, "")


def reclaim(home, cache, token, now):
    directory, name = posixpath.split(cache.rel)
    with open_dir(home, directory) as fd:
        before = snapshot(fd, name, cache, now)
        if before.token(cache) != token:
            raise Skip("changed since review")
        live = activity()
        live.guard(home, cache)
        before.idle(live)
        check_references(home, cache)
        check_siblings(fd, name)
        with open_dir(home, directory) as current:
            if not os.path.samestat(os.fstat(fd), os.fstat(current)):
                raise Skip("parent replaced")
        matches(fd, name, before.nodes[""])
        hold = HOLD + name + "-" + secrets.token_hex(12)
        location = posixpath.join(directory, hold)
        relocate(fd, name, hold)
        deleting = False
        try:
            after = snapshot(fd, hold, cache, now, staged=True)
            # The root ctime alone changes on rename.
            expected = before.nodes.copy()
            expected[""] = expected[""][:-1] + after.nodes[""][-1:]
            if after.nodes != expected:
                raise Skip("changed while setting aside")
            live = activity()
            live.guard(home, cache, location)
            after.idle(live)
            check_references(home, cache)
            with open_dir(home, directory) as check:
                if not os.path.samestat(os.fstat(fd), os.fstat(check)):
                    raise Skip("parent replaced")
            check_siblings(fd, name, hold)
            deleting = True
            discard(fd, hold, after)
        except BaseException:
            try:
                matches(fd, hold, before.nodes[""], changed_directory=True)
                relocate(fd, hold, name)
            except (Skip, OSError):
                raise Stop("preserved hold needs review at ~/" + location) from None
            if deleting:
                raise Stop("possible partial removal, restored remaining entries at ~/" + cache.rel) from None
            raise
        return before.size


def review(home, cache, now, live):
    try:
        live.guard(home, cache)
        check_references(home, cache)
        parent, name = posixpath.split(cache.rel)
        with open_dir(home, parent) as fd:
            check_siblings(fd, name)
            tree = snapshot(fd, name, cache, now)
            tree.idle(live)
        return {"path": cache.rel, "id": tree.token(cache),
                "cold_days": cache.days, "allocated_bytes": tree.size}
    except (Skip, OSError) as exc:
        reason = str(exc) if isinstance(exc, Skip) else "missing, changed or inaccessible"
        return {"path": cache.rel, "reason": reason}


def scan(home, now, result):
    live = activity()
    plan = {}
    for cache in discover(home, result["skipped"]):
        entry = review(home, cache, now, live)
        if "id" not in entry:
            result["skipped"].append(entry)
            continue
        if entry["id"] in plan:
            raise Blind("ambiguous review ID")
        plan[entry["id"]] = cache
        result["eligible"].append(entry)
    result["eligible"].sort(key=lambda entry: -entry["allocated_bytes"])
    return plan


def measure(home, rel, row):
    try:
        with open_dir(home, rel):
            raw = command(["/usr/bin/du", "-skxP", str(home / rel)], timeout=120)
            row["allocated_bytes"] = int(raw.split()[0]) * 1024
    except FileNotFoundError:
        return False
    except (Blind, Skip, ValueError, OSError):
        row["status"] = "unavailable or timed out"
    return True


def inventory(home, skipped):
    """Size-only review. Avoid personal directories, home-wide walks and links."""
    for row in skipped:
        # Never walk an unrecognized location or a rejected parent.
        if row["reason"] in {"related process is running", "recent change or access"}:
            measure(home, row["path"], row)
    rows = []
    for label, path in INVENTORY.items():
        row = {"category": label}
        if measure(home, path, row):
            rows.append(row)
    return sorted(rows, key=lambda r: -r.get("allocated_bytes", 0))


def account_home():
    if sys.platform != "darwin" or sys.version_info < (3, 9):
        raise Blind("requires macOS and Python 3.9+")
    if os.getuid() == 0 or os.getuid() != os.geteuid():
        raise Blind("run as the logged-in account without elevation")
    home = Path(pwd.getpwuid(os.getuid()).pw_dir)
    if os.environ.get("HOME") != str(home):
        raise Blind("HOME differs from the account home")
    if home.parent != Path("/Users") or home.resolve(strict=True) != home or home.name == "Shared":
        raise Blind("requires an unredirected local account home in /Users")
    with open_dir(home) as fd:
        if os.fstat(fd).st_dev != os.stat("/System/Volumes/Data").st_dev:
            raise Blind("home is not on the Mac data volume")
    return home


def review_id(value):
    if not re.fullmatch("[0-9a-f]{24}", value):
        raise argparse.ArgumentTypeError("expected a review ID from this Mac")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--inventory", action="store_true", help="also measure protected stores (read-only)")
    modes.add_argument("--apply", metavar="ID", type=review_id, nargs="+",
                       help="revalidate and remove only these reviewed IDs")
    args = parser.parse_args(argv)
    result = {"mode": "apply" if args.apply else "scan", "eligible": [], "skipped": [], "removed": []}
    status = 0
    home = None
    try:
        home = account_home()
        result["free_before_bytes"] = shutil.disk_usage(home).free
        # Non-blocking lock, no lockfile to abandon or accidentally follow.
        with open(__file__, "rb") as script:
            fcntl.flock(script, fcntl.LOCK_EX | fcntl.LOCK_NB)
            now = time.time_ns()
            plan = scan(home, now, result)
            if args.inventory:
                result["protected_inventory"] = inventory(home, result["skipped"])
            if args.apply:
                if len(set(args.apply)) != len(args.apply) or not set(args.apply) <= plan.keys():
                    raise Blind("a review ID is stale, unavailable or repeated; rescan")
                result["free_before_bytes"] = shutil.disk_usage(home).free
                for token in args.apply:
                    cache = plan[token]
                    try:
                        size = reclaim(home, cache, token, now)
                        result["removed"].append({"path": cache.rel, "allocated_bytes": size})
                    except (Skip, OSError) as exc:
                        reason = str(exc) if isinstance(exc, Skip) else "changed or inaccessible"
                        result["skipped"].append({"path": cache.rel, "reason": reason})
                        raise Stop("batch stopped at first failed recheck") from None
    except (Blind, Stop, Skip, OSError, KeyError, KeyboardInterrupt) as exc:
        result["stopped"] = (str(exc) if isinstance(exc, (Blind, Stop, Skip)) else
                             "inspection interrupted, inaccessible or already running")
        status = 2
    if home and "free_before_bytes" in result:
        try:
            result["free_after_bytes"] = shutil.disk_usage(home).free
            result["net_free_change_bytes"] = result["free_after_bytes"] - result["free_before_bytes"]
        except OSError:
            result["measurement"] = "final free space unavailable"
            status = 2
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return status


if __name__ == "__main__":
    sys.exit(main())
