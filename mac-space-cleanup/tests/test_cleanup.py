"""Run on macOS with /usr/bin/python3 -IB tests/test_cleanup.py -v.

Every mutation goes through a disposable home. The synthetic clock ages fixtures
without changing machine time. No real cache needs to exist.
"""
import contextlib
import fcntl
import io
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import mac_space as m

IDLE = m.Activity(set(), set(), "")
WEB = "Library/Application Support/Antigravity/Cache"
ITEM = "Cache_Data/aabbccdd11223344_0"
NPX = ".npm/_npx/0099aabbccddeeff"


@unittest.skipUnless(sys.platform == "darwin" and os.getuid() != 0, "unprivileged macOS tests")
class Cleanup(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.home = self.base / "home"
        self.home.mkdir(mode=0o700)
        self.now = time.time_ns() + 45 * m.DAY
        self.file = self.write(WEB + "/" + ITEM)
        self.root = self.home / WEB
        self.personal = self.write("Documents/important.txt")
        self.sentinel = self.base / "outside"
        self.sentinel.write_bytes(b"hands off")
        self.probe = mock.patch.object(m, "activity", return_value=IDLE).start()
        self.addCleanup(mock.patch.stopall)
        mock.patch.object(m, "account_home", return_value=self.home).start()
        mock.patch.object(m.time, "time_ns", return_value=self.now).start()

    def tearDown(self):
        self.assertEqual(self.personal.read_bytes(), b"fixture")
        self.assertEqual(self.sentinel.read_bytes(), b"hands off")

    def write(self, rel, data=b"fixture"):
        p = self.home / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        return p

    def cli(self, *args, status=0):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            rc = m.main(list(args))
        result = json.loads(output.getvalue())
        self.assertEqual(rc, status, result)
        return result

    def ids(self):
        return [row["id"] for row in self.cli()["eligible"]]

    def test_review_apply_repeat(self):
        self.write(WEB + "/Cache_Data/index")
        doc = self.write("Downloads/family.jpg")
        trash = self.write(".Trash/archive")
        session = self.write("Library/Application Support/Antigravity/Local Storage/data")
        review = self.cli()
        self.assertEqual(review["removed"], [])
        self.assertEqual(self.file.read_bytes(), b"fixture")
        token, = self.ids()
        outcome = self.cli("--apply", token)
        self.assertEqual(outcome["removed"][0]["path"], WEB)
        self.assertFalse(self.root.exists())
        self.assertEqual(self.ids(), [])
        self.assertEqual(self.cli("--apply", token, status=2)["removed"], [])
        self.assertTrue(all(x.exists() for x in (doc, trash, session)))

    def test_recognized_tool_layouts(self):
        files = [
            ".gradle/caches/10.2.1/transforms/" + "f" * 32 + "/transformed/classes.jar",
            ".gradle/caches/build-cache-1/" + "1" * 32,
            ".npm/_cacache/content-v2/sha512/01/ab/" + "a" * 124,
            "Library/Caches/pnpm/metadata-v1.3/registry.npmjs.org/simple.json",
            "Library/Caches/pnpm/v12/metadata-full/https%3A+registry.npmjs.org/@team/pkg.json",
            "Library/Caches/pip/http-v2/0/a/b/1/2/" + "3" * 56 + ".body",
            "Library/Caches/go-build/0f/" + "0f" * 32 + "-a",
            "Library/Caches/com.spotify.client/Browser/Cache/Cache_Data/index",
            "Library/Application Support/Code/CachedData/" + "2" * 40 + "/chrome/js/index",
        ]
        paths = [self.write(x) for x in files]
        tokens = self.ids()
        self.assertEqual(len(tokens), len(files) + 1)
        self.cli("--apply", *tokens)
        self.assertFalse(any(p.exists() for p in paths))

    def make_npx(self):
        self.write(NPX + "/package.json", b"{}")
        self.write(NPX + "/package-lock.json", b"{}")
        self.write(NPX + "/node_modules/tool/cli.js")
        launch = self.home / NPX / "node_modules/.bin/test"
        launch.parent.mkdir()
        return launch

    def test_npx_confined_launcher_and_selective_apply(self):
        link = self.make_npx()
        link.symlink_to("../tool/cli.js")
        store = self.write("Library/pnpm/store/v42/shared")
        self.write(".npm/_npx/unrecognized/notes")
        found = {r["path"]: r["id"] for r in self.cli()["eligible"]}
        self.assertEqual(set(found), {WEB, NPX})
        self.cli("--apply", found[NPX])
        self.assertFalse((self.home / NPX).exists())
        self.assertTrue(self.file.exists() and store.exists())

    def test_npx_launcher_cannot_escape(self):
        link = self.make_npx()
        for target in (str(self.sentinel), "../../../../../outside", "../missing"):
            link.symlink_to(target)
            self.assertEqual([r["path"] for r in self.cli()["eligible"]], [WEB])
            link.unlink()

    def test_persistent_launcher_is_kept_even_when_idle(self):
        link = self.make_npx()
        link.symlink_to("../tool/cli.js")
        user_bin = self.home / ".local/bin"
        user_bin.mkdir(parents=True)
        shortcut = user_bin / "tool"
        shortcut.symlink_to(os.path.relpath(link, user_bin))
        self.assertEqual([r["path"] for r in self.cli()["eligible"]], [WEB])
        shortcut.unlink()
        with mock.patch.dict(os.environ, {"PATH": str(link.parent)}):
            self.assertEqual([r["path"] for r in self.cli()["eligible"]], [WEB])
        self.assertEqual(len(self.ids()), 2)

    def test_busy_family_or_direct_argument(self):
        token, = self.ids()
        for argv in ("/applications/antigravity.app/contents/macos/antigravity helper",
                     "run " + m.normalized(str(self.file)), "helper " + m.normalized(WEB + "/")):
            self.probe.return_value = m.Activity(set(), set(), argv)
            self.cli("--apply", token, status=2)
            self.assertTrue(self.file.exists())

    def test_probe_failure_denies_apply(self):
        token, = self.ids()
        self.probe.side_effect = m.Blind("inspection failed")
        self.assertEqual(self.cli("--apply", token, status=2)["removed"], [])
        self.assertTrue(self.file.exists())

    def test_stale_plan_stops_whole_batch(self):
        second = self.write(".gradle/caches/build-cache-1/" + "a" * 32)
        tokens = self.ids()
        self.assertEqual(len(tokens), 2)
        second.write_bytes(b"changed since review")
        self.cli("--apply", *tokens, status=2)
        self.assertTrue(self.file.exists() and second.exists())
        self.cli("--apply", *tokens[:1], *tokens[:1], status=2)
        self.assertTrue(self.file.exists())

    def test_new_file_during_review_survives(self):
        token, = self.ids()
        late = self.write(WEB + "/Cache_Data/index")
        self.cli("--apply", token, status=2)
        self.assertTrue(late.exists() and self.file.exists())

    def test_stop_at_first_mid_batch_change(self):
        second = self.write(".gradle/caches/build-cache-1/" + "a" * 32)
        third = self.write("Library/Caches/go-build/trim.txt")
        by_path = {entry["path"]: entry["id"] for entry in self.cli()["eligible"]}
        tokens = [by_path[path] for path in (WEB, ".gradle/caches/build-cache-1",
                                             "Library/Caches/go-build")]

        def change_second():
            if not self.root.exists():
                second.write_bytes(b"busy building")
            return IDLE

        self.probe.side_effect = change_second
        result = self.cli("--apply", *tokens, status=2)
        self.assertEqual([item["path"] for item in result["removed"]], [WEB])
        self.assertEqual(second.read_bytes(), b"busy building")
        self.assertTrue(third.exists())

    def test_private_and_unexpected_tool_entries(self):
        self.make_npx()
        private = self.write(NPX + "/node_modules/tool/.env.production")
        stray = self.write(".gradle/caches/9.9/transforms/" + "a" * 32 + "/metadata.bin/keep.txt")
        self.assertEqual([r["path"] for r in self.cli()["eligible"]], [WEB])
        self.assertTrue(private.exists() and stray.exists())

    def test_sibling_lock_created_during_review(self):
        token, = self.ids()
        lock = self.write(WEB + ".lock")
        self.cli("--apply", token, status=2)
        self.assertTrue(self.file.exists() and lock.exists())

    def test_live_advisory_lock_even_if_probe_missed_it(self):
        token, = self.ids()
        with self.file.open("rb") as held:
            fcntl.flock(held, fcntl.LOCK_SH | fcntl.LOCK_NB)
            result = self.cli("--apply", token, status=2)
            self.assertEqual(result["removed"], [])
            self.assertEqual(self.file.read_bytes(), b"fixture")

    def test_swap_while_staging_rolls_back_without_following_link(self):
        token, = self.ids()
        old = m.relocate

        def change(fd, src, dst):
            old(fd, src, dst)
            if dst.startswith(m.HOLD):
                staged = self.root.parent / dst / ITEM
                staged.rename(staged.with_name("original"))
                staged.symlink_to(self.sentinel)

        with mock.patch.object(m, "relocate", side_effect=change):
            result = self.cli("--apply", token, status=2)
        self.assertFalse(result["removed"])
        self.assertTrue(self.file.is_symlink())
        self.assertEqual(self.file.with_name("original").read_bytes(), b"fixture")

    def test_recent_file_and_read(self):
        with mock.patch.object(m.time, "time_ns", return_value=self.now - 45 * m.DAY):
            self.assertEqual(self.ids(), [])
        os.utime(self.file, ns=(self.now - m.DAY, self.now - 44 * m.DAY))
        self.assertEqual(self.ids(), [])

    def test_reject_unknown_content_lock_and_special_files(self):
        for name in ["index.lock", "index.pid", "notes.txt", "workspace.db", ".git", "budget.xlsx"]:
            extra = self.write(WEB + "/Cache_Data/" + name)
            self.assertEqual(self.ids(), [])
            extra.unlink()
        self.file.unlink()
        os.mkfifo(self.file)
        self.assertEqual(self.ids(), [])

    def test_directory_and_leaf_links_and_parent_swap(self):
        token, = self.ids()
        saved = self.root.parent.with_name("saved")
        self.root.parent.rename(saved)
        self.root.parent.symlink_to(saved, target_is_directory=True)
        self.cli("--apply", token, status=2)
        self.assertTrue((saved / "Cache" / ITEM).exists())
        self.root.parent.unlink()
        saved.rename(self.root.parent)
        self.file.unlink()
        self.file.symlink_to(self.sentinel)
        self.assertEqual(self.ids(), [])
        self.file.unlink()
        os.link(self.sentinel, self.file)
        self.assertEqual(self.ids(), [])

    def test_permissions_and_device(self):
        self.root.chmod(0o777)
        self.assertEqual(self.ids(), [])
        original = self.file.stat()
        with self.assertRaises(m.Skip):
            m.check_node(original, original.st_dev + 1)
        with mock.patch.object(m.os, "getuid", return_value=original.st_uid + 1), self.assertRaises(m.Skip):
            m.check_node(original, original.st_dev)

    def test_activity_just_before_stage_and_after_stage(self):
        token, = self.ids()
        active = m.Activity({(self.file.stat().st_dev, self.file.stat().st_ino)}, set(), "")
        for samples in [[IDLE, active], [IDLE, IDLE, active], [IDLE, IDLE, m.Blind("probe failed")]]:
            self.probe.side_effect = samples
            outcome = self.cli("--apply", token, status=2)
            self.assertEqual(outcome["removed"], [])
            self.assertTrue(self.file.exists())
            self.assertFalse(list(self.root.parent.glob(m.HOLD + "*")))
            self.probe.side_effect = None
            token, = self.ids()

    def test_hold_does_not_overwrite_recreated_cache(self):
        token, = self.ids()
        def late_activity():
            if not self.root.exists():
                self.write(WEB + "/" + ITEM, b"new app data")
            return IDLE
        self.probe.side_effect = late_activity
        result = self.cli("--apply", token, status=2)
        self.assertIn("hold", result["stopped"])
        self.assertEqual(self.file.read_bytes(), b"new app data")
        held, = self.root.parent.glob(m.HOLD + "*")
        self.assertEqual((held / ITEM).read_bytes(), b"fixture")
        self.assertEqual(self.ids(), [])

    def test_insertion_before_discard_is_not_removed(self):
        token, = self.ids()
        def change():
            if not self.root.exists():
                held, = self.root.parent.glob(m.HOLD + "*")
                (held / "fresh").write_bytes(b"new")
            return IDLE
        self.probe.side_effect = change
        self.cli("--apply", token, status=2)
        self.assertEqual((self.root / "fresh").read_bytes(), b"new")
        self.assertTrue(self.file.exists())

    def test_inventory_never_returns_ids_for_protected_stores(self):
        protected = [self.write(base + "/fixture") for base in m.INVENTORY.values()]
        result = self.cli("--inventory")
        self.assertEqual(len(result["protected_inventory"]), len(protected))
        self.assertEqual([r["path"] for r in result["eligible"]], [WEB])
        self.assertTrue(all("id" not in r for r in result["protected_inventory"]))
        self.assertTrue(all(p.exists() for p in protected))

    def test_busy_cache_estimate_is_not_a_cleanup_candidate(self):
        self.probe.return_value = m.Activity(set(), set(), "antigravity")
        result = self.cli("--inventory")
        self.assertEqual(result["eligible"], [])
        self.assertGreater(result["skipped"][0]["allocated_bytes"], 0)
        self.assertNotIn("id", result["skipped"][0])
        self.assertTrue(self.file.exists())

    def test_no_override_paths_or_force(self):
        for args in [["--apply"], ["--apply", str(self.file)], ["--force"], ["--apply", "0"*24, "--inventory"]]:
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                m.main(args)
        self.assertTrue(self.file.exists())

    def test_concurrent_run_skips(self):
        token, = self.ids()
        with open(m.__file__, "rb") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.cli("--apply", token, status=2)
        self.assertTrue(self.file.exists())



REAL_ACTIVITY = m.activity


@unittest.skipUnless(sys.platform == "darwin" and os.getuid() != 0, "requires macOS")
class MacProbes(unittest.TestCase):
    def test_forbid_overrides_and_elevation(self):
        with mock.patch.dict(os.environ, {"HOME": "/tmp/example"}), self.assertRaises(m.Blind):
            m.account_home()
        with mock.patch.object(m.os, "getuid", return_value=0), self.assertRaises(m.Blind):
            m.account_home()

    def test_real_preflight_rechecks_between_invocations(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder).resolve()
            app = "Fixture" + m.secrets.token_hex(6)
            data = home / WEB.replace("Antigravity", app) / ITEM
            data.parent.mkdir(parents=True)
            data.write_bytes(b"disposable cache")
            future = time.time_ns() + 20 * m.DAY
            with mock.patch.object(m, "account_home", return_value=home), \
                    mock.patch.object(m.time, "time_ns", return_value=future), \
                    mock.patch.dict(m.APPS, {app: app.lower()}):
                with contextlib.redirect_stdout(io.StringIO()) as report:
                    self.assertEqual(m.main([]), 0, report.getvalue())
                candidate, = json.loads(report.getvalue())["eligible"]
                with data.open("rb"), contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(m.main(["--apply", candidate["id"]]), 2)
                self.assertTrue(data.exists())
                with contextlib.redirect_stdout(io.StringIO()) as fresh:
                    self.assertEqual(m.main([]), 0, fresh.getvalue())
                fresh_id = json.loads(fresh.getvalue())["eligible"][0]["id"]
                with contextlib.redirect_stdout(io.StringIO()) as applied:
                    self.assertEqual(m.main(["--apply", fresh_id]), 0, applied.getvalue())
                self.assertFalse(data.exists())

    def test_real_open_descriptor_cwd_and_command_reference(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder).resolve()
            cache = home / WEB
            cache.mkdir(parents=True)
            file = cache / "name with a\nnewline"
            file.write_bytes(b"example")
            child = subprocess.Popen(
                ["/usr/bin/python3", "-IB", "-c",
                 "import sys;f=open(sys.argv[1]);print('held',flush=True);sys.stdin.read()",
                 str(file)], cwd=cache, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            try:
                self.assertEqual(child.stdout.readline(), b"held\n")
                live = REAL_ACTIVITY()
                self.assertIn(m.normalized(str(cache)), live.commands)
                for path in [file, cache]:
                    s = path.stat()
                    self.assertIn((s.st_dev, s.st_ino), live.identities)
                # Verify open-file detection independently from process naming.
                live.commands = ""
                with self.assertRaises(m.Skip):
                    live.guard(home, m.Cache(WEB, "Antigravity", "web"))
            finally:
                child.communicate(timeout=10)

    def test_truncated_records_fail_closed(self):
        for value in [b"p55\0\nf10\0tREG\0\n", b"p55\0\n", b"p45",
                      b"p55\0\nf3\0nvnode: FD unavailable\0\n"]:
            with mock.patch.object(m, "command", return_value=value), self.assertRaises(m.Blind):
                REAL_ACTIVITY()

    def test_failed_commands_and_diagnostics_block_activity(self):
        for output in [subprocess.CompletedProcess([], 0, b"data", b"warning"),
                       subprocess.CompletedProcess([], 0, b"", b""),
                       subprocess.TimeoutExpired("lsof", 1), subprocess.CalledProcessError(2, "ps")]:
            with mock.patch.object(m.subprocess, "run", side_effect=[output]), self.assertRaises(m.Blind):
                REAL_ACTIVITY()


if __name__ == "__main__":
    unittest.main()
