import os, pathlib, subprocess, tempfile, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent


def sh(script, home, *args):
    return subprocess.run(["bash", str(ROOT / script), *args], env={**os.environ, "HOME": str(home)},
                          capture_output=True, text=True)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = pathlib.Path(self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        self.claude = self.home / ".claude"

    def test_installs_core_and_import_once(self):
        self.assertEqual(sh("install.sh", self.home).returncode, 0)
        sh("install.sh", self.home)
        self.assertEqual((self.claude / "breve.md").read_text(), (ROOT / "core.md").read_text())
        self.assertEqual((self.claude / "CLAUDE.md").read_text().count("@~/.claude/breve.md"), 1)

    def test_keeps_existing_claude_md(self):
        self.claude.mkdir()
        (self.claude / "CLAUDE.md").write_text("my rules\n")
        sh("install.sh", self.home)
        t = (self.claude / "CLAUDE.md").read_text()
        self.assertTrue(t.startswith("my rules\n"))
        self.assertIn("@~/.claude/breve.md", t)

    def test_skill_and_module(self):
        r = sh("install.sh", self.home, "--skill", "--module", "dev")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue((self.claude / "skills/b/SKILL.md").exists())
        self.assertTrue((self.claude / "skills/b/BREVE.md").exists())
        self.assertTrue((self.claude / "breve/modules/dev.md").exists())
        sh("install.sh", self.home, "--module", "dev")
        self.assertEqual((self.claude / "CLAUDE.md").read_text().count("@~/.claude/breve/modules/dev.md"), 1)

    def test_unknown_module_fails(self):
        self.assertNotEqual(sh("install.sh", self.home, "--module", "nope").returncode, 0)

    def test_doctor(self):
        self.assertNotEqual(sh("tools/doctor.sh", self.home).returncode, 0)  # nothing installed
        sh("install.sh", self.home)
        r = sh("tools/doctor.sh", self.home)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        (self.claude / "breve.md").write_text("# BREVE B2 core\n")
        r = sh("tools/doctor.sh", self.home)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("version", r.stdout)

    def test_doctor_missing_import(self):
        sh("install.sh", self.home)
        (self.claude / "CLAUDE.md").write_text("nothing\n")
        r = sh("tools/doctor.sh", self.home)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("import", r.stdout)


if __name__ == "__main__":
    unittest.main()
