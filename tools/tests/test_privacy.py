import sys
import subprocess
import tempfile
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_privacy


class PrivacyTests(unittest.TestCase):
    def test_raw_screenshots_logs_and_metadata_cannot_be_tracked(self):
        for name in [
            "testresults/old/app.png",
            "testresults/old/logcat.txt",
            "testresults/old/run.json",
        ]:
            with self.subTest(name=name):
                self.assertTrue(check_privacy.tracked_errors([name]))

    def test_private_telemetry_store_paths_are_rejected_but_reviewable_aggregates_are_allowed(self):
        for name in (
            "cache/telemetry/events-20261020-000000.jsonl",
            "cache/telemetry/key",
            "cache/context-state.json",
            "cache/context-state.tmp",
            "host/Telemetry/events.jsonl",
        ):
            self.assertTrue(check_privacy.tracked_errors([name]))
            self.assertTrue(check_privacy.public_member_errors(name, b"{}"))
        self.assertEqual(
            check_privacy.tracked_errors(
                [
                    "docs/graph-usage-summary.json",
                    "tools/graph_telemetry.py",
                    "src/telemetry/monitor.py",
                ]
            ),
            [],
        )
        self.assertEqual(
            check_privacy.public_member_errors("host/graph-usage-summary.json", b"{}"), []
        )

    def test_legacy_graph_cache_paths_are_rejected_without_blocking_source_or_summaries(self):
        for name in [
            ".code-review-graph/graph.db",
            ".codegraph/graph.db",
            ".graph-first/session.json",
            "graphify-out/graph.json",
            "host/.CODEGRAPH/graph.db-wal",
            "host/.code-review-graph/README.md",
            "host/graphify-out/summary.md",
            "agent-graph-first/runtime.json",
            "nested\\.graph-first\\session.json",
        ]:
            with self.subTest(name=name):
                self.assertTrue(check_privacy.tracked_errors([name]))
                self.assertTrue(check_privacy.public_member_errors(name, b"{}"))
        for name in [
            "tools/check_privacy.py",
            "docs/GRAPH_FIRST.md",
            "docs/graph-usage-summary.json",
        ]:
            self.assertEqual(check_privacy.tracked_errors([name]), [])
            self.assertEqual(check_privacy.public_member_errors(name, b"{}"), [])
        self.assertTrue(
            check_privacy.public_member_errors("host/renamed.txt", b"SQLite format 3\0")
        )

    def test_public_input_rejects_cache_root_and_ancestors(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for folder in (root / ".GrApH-FiRsT", root / ".codegraph" / "run", root / "ordinary"):
                folder.mkdir(parents=True)
                (folder / "state.json").write_text("{}", encoding="utf-8")
            for folder in (root / ".GrApH-FiRsT", root / ".codegraph" / "run"):
                with self.subTest(folder=folder.name):
                    self.assertTrue(check_privacy.public_errors(folder))
            self.assertEqual(check_privacy.public_errors(root / "ordinary"), [])

    def test_force_indexed_ignored_graph_cache_fails_candidate_and_repository_guards(self):
        import review_gate

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / ".gitignore").write_text(".codegraph/\n", encoding="utf-8")
            (root / ".codegraph").mkdir()
            (root / ".codegraph/graph.db").write_bytes(b"SQLite format 3\0synthetic")
            self.assertEqual(check_privacy.repository_errors(root), [])
            subprocess.run(["git", "add", "-f", ".codegraph/graph.db"], cwd=root, check=True)
            self.assertTrue(check_privacy.repository_errors(root))
            with self.assertRaisesRegex(ValueError, "Private graph"):
                review_gate.candidate(root)

    def test_safe_summaries_and_application_assets_are_allowed(self):
        self.assertEqual(
            [],
            check_privacy.tracked_errors(
                [
                    "testresults/README.md",
                    "testresults/v1/archive.json",
                    "assets/icon.png",
                    "app/src/main/res/drawable/logo.xml",
                ]
            ),
        )

    def test_public_host_rejects_media_nested_archives_and_device_metadata(self):
        for name, data in [
            ("app.png", b"image"),
            ("host/data.zip", b"archive"),
            ("run.json", b"{}"),
            ("device/log.txt", b"personal"),
        ]:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                path = folder / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
                self.assertTrue(check_privacy.public_errors(folder))

    def test_renamed_capture_is_rejected_by_signature(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            (folder / "host.txt").write_bytes(b"\x89PNG\r\n\x1a\nprivate")
            self.assertTrue(check_privacy.public_errors(folder))

    def test_public_member_guard_handles_posix_names_and_uncompressed_signatures(self):
        for name, prefix in [
            ("host/SCREENSHOTS/report.txt", b"text"),
            ("host/Logcat.txt", b"text"),
            ("host/nested.ZIP", b"text"),
            ("host/report.txt", b"\x89PNG\r\n\x1a\n"),
            ("host/report.txt", b"\xff\xd8\xff"),
            ("host/report.txt", b"GIF89a"),
            ("host/report.txt", b"RIFFxxxxWEBP"),
            ("host/report.txt", b"PK\x03\x04"),
            ("host/report.txt", b"7z\xbc\xaf\x27\x1c"),
        ]:
            with self.subTest(name=name, prefix=prefix):
                self.assertTrue(check_privacy.public_member_errors(name, prefix))
        self.assertEqual(
            [],
            check_privacy.public_member_errors("host/test-results/TEST-host.xml", b"<testsuite/>"),
        )

    def test_current_host_reports_pass_without_uploading_other_runs(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            folder = base / "current"
            folder.mkdir()
            (folder / "source-commit.txt").write_text("fixture", encoding="utf-8")
            (base / "private.png").write_bytes(b"private")
            self.assertEqual([], check_privacy.public_errors(folder))

    def test_empty_and_linked_public_inputs_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            self.assertTrue(check_privacy.public_errors(folder))
            try:
                (folder / "linked").symlink_to(folder, target_is_directory=True)
            except OSError as error:
                self.skipTest(f"Symlink privilege unavailable: {error}")
            self.assertTrue(check_privacy.public_errors(folder))
            cache_run = folder / ".graph-first" / "run"
            cache_run.mkdir(parents=True)
            (cache_run / "state.json").write_text("{}", encoding="utf-8")
            alias = folder / "alias"
            alias.symlink_to(cache_run.parent, target_is_directory=True)
            self.assertTrue(check_privacy.public_errors(alias / "run"))

    def test_repository_guard_checks_new_index_paths_and_ignored_local_capture(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "testresults").mkdir()
            (root / ".gitignore").write_text("private/\n", encoding="utf-8")
            (root / "private").mkdir()
            (root / "private/app.png").write_bytes(b"private")
            self.assertEqual([], check_privacy.repository_errors(root))
            (root / "testresults/app.png").write_bytes(b"private")
            subprocess.run(["git", "add", "testresults/app.png"], cwd=root, check=True)
            self.assertTrue(check_privacy.repository_errors(root))

    def test_review_candidate_and_committed_refs_reject_raw_paths(self):
        import review_gate

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            (root / "testresults").mkdir()
            (root / "testresults/app.png").write_bytes(b"private")
            subprocess.run(["git", "add", "testresults/app.png"], cwd=root, check=True)
            with self.assertRaisesRegex(ValueError, "Raw evidence"):
                review_gate.candidate(root)
            subprocess.run(
                [
                    "git",
                    "-c",
                    "user.name=Fixture",
                    "-c",
                    "user.email=fixture@example.invalid",
                    "commit",
                    "-qm",
                    "fixture",
                ],
                cwd=root,
                check=True,
            )
            with self.assertRaisesRegex(ValueError, "Raw evidence"):
                review_gate.candidate(root, "HEAD")
