"""Independent UI reference freshness and approval acceptance."""

import copy
import hashlib
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch
import zlib

import project as common
import ui_reference


class RepoCase(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        for args in (
            ("init", "-q"),
            ("config", "user.name", "Fixture"),
            ("config", "user.email", "fixture@example.invalid"),
        ):
            self.git(*args)
        self.put(".gitignore", "artifacts/\n.local/\n")

    def git(self, *args):
        return common.git(self.root, *args).strip()

    def put(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")


class UIReferenceTests(RepoCase):
    def catalog(self):
        self.put("src/view.py", "# UI\n")

        def chunk(kind, body):
            return (
                struct.pack(">I", len(body))
                + kind
                + body
                + struct.pack(">I", zlib.crc32(kind + body))
            )

        image = (
            b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"\x00\xff\xff\xff"))
            + chunk(b"IEND", b"")
        )
        path = self.root / "docs/ui-reference/main.png"
        path.parent.mkdir(parents=True)
        path.write_bytes(image)
        data = {
            "schema_version": 1,
            "mode": "ui",
            "source_patterns": ["src/**"],
            "required_states": ["phone/main"],
            "source_hashes": ui_reference.source_hashes(self.root, ["src/**"]),
            "entries": [
                {
                    "state": "phone/main",
                    "image": "main.png",
                    "sha256": hashlib.sha256(image).hexdigest(),
                    "dimensions": [1, 1],
                    "reviewer": "Synthetic fixture reviewer",
                    "approved_at": "2026-10-17T00:00:00Z",
                    "evidence": "Fixture, not a product approval",
                    "configuration": "1x1 fixture",
                }
            ],
        }
        common.write_json(self.root / "docs/ui-reference/catalog.json", data)
        return data

    def test_latest_reference_rejects_source_and_image_changes(self):
        data = self.catalog()
        ui_reference.validate(self.root)
        self.put("src/view.py", "# changed UI\n")
        with self.assertRaisesRegex(ValueError, "stale"):
            ui_reference.validate(self.root)
        data["source_hashes"] = ui_reference.source_hashes(self.root, ["src/**"])
        common.write_json(self.root / "docs/ui-reference/catalog.json", data)
        (self.root / "docs/ui-reference/main.png").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "image changed"):
            ui_reference.validate(self.root)

    def test_missing_states_approval_and_unsafe_images_are_rejected(self):
        data = self.catalog()
        for field, value in (
            ("reviewer", ""),
            ("image", "../outside.png"),
            ("approved_at", "yesterday"),
        ):
            candidate = copy.deepcopy(data)
            candidate["entries"][0][field] = value
            common.write_json(self.root / "docs/ui-reference/catalog.json", candidate)
            with self.assertRaises((ValueError, OSError)):
                ui_reference.validate(self.root)
        data["required_states"].append("monitor/main/r90")
        common.write_json(self.root / "docs/ui-reference/catalog.json", data)
        with self.assertRaisesRegex(ValueError, "states"):
            ui_reference.validate(self.root)

    def test_no_ui_requires_explicit_empty_scope_and_reason(self):
        catalog = self.root / "docs/ui-reference/catalog.json"
        common.write_json(
            catalog,
            {
                "schema_version": 1,
                "mode": "no-ui",
                "reason": "CLI only",
                "entries": [],
                "source_patterns": [],
            },
        )
        ui_reference.validate(self.root)
        common.write_json(catalog, {"schema_version": 1, "mode": "no-ui", "entries": []})
        with self.assertRaises(ValueError):
            ui_reference.validate(self.root)

    def test_source_inventory_git_has_a_deadline(self):
        with patch.object(
            ui_reference.subprocess, "check_output", return_value=b""
        ) as git_inventory:
            self.assertEqual(ui_reference.source_hashes(self.root, []), {})
        self.assertEqual(git_inventory.call_args.kwargs["timeout"], 5)

    def test_source_inventory_preserves_leading_whitespace_in_filenames(self):
        self.put(" leading.py", "# source with a leading filename space\n")
        selected = ui_reference.source_hashes(self.root, ["*.py"])
        self.assertIn(" leading.py", selected)
