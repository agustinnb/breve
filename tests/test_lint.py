import os, pathlib, shutil, sys, tempfile, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import lint


def errs(m): return lint.lint_message(m)[0]
def warns(m): return lint.lint_message(m)[1]


class MessageTests(unittest.TestCase):
    def test_valid_orders(self):
        for m in ["b fix login 500 #shop staging | ~db !test %npm test",
                  "b test then deploy staging else status",
                  "b add dark mode ui #blog | !mob,desk %playwright",
                  "b arreglar tipos en f:src/types.ts v0",
                  "b fix flaky checkout test *3 t:10m $:2 tok:50k",
                  "b change button color dry ro // just look",
                  "b #shop ~db %npm test\n  fix login 500\n  fix cart crash",
                  "b fix login ?? ^1 v-",
                  "b ^1 fix login 500 ; ^2 fix footer typo",
                  "go"]:
            self.assertEqual(errs(m), [], m)

    def test_valid_replies(self):
        for m in ["done fix login 500 | f: app/auth.ts:42 | ver: npm test 118/118",
                  "error test | at: auth.spec.ts:18 | e: expected 200, got 500",
                  "ASK toggle | a) header b) system only | rec:a",
                  "OBJ fix typo | why: asserted in 3 tests",
                  "HAND obj | done: x | left: y | f: a.ts:1 | ctx: z",
                  "NOOP fix login 500 | why: already fixed",
                  "ACK fix login 500 | eta: 5m",
                  "PART refactor utils | left: 2 callers | nx: change callers"]:
            self.assertEqual(errs(m), [], m)

    def test_b2_names_are_errors(self):
        for m in ["b chg x", "b rm x", "b mv x", "b rev x", "b test ;ok deploy staging", "OK fix x | ver: y",
                  "ERR x | at: a | e: b"]:
            self.assertTrue(errs(m), m)

    def test_short_names_are_errors(self):
        for m in ["b dep prod", "b rf x", "b sum x", "b res x", "b cln x", "b st"]:
            self.assertTrue(any("use" in e for e in errs(m)), m)
        for m in ["b fix x stg", "b fix x loc"]:
            self.assertEqual(errs(m), [], m)
            self.assertTrue(any("use" in w for w in warns(m)), m)
        self.assertEqual(errs("b deploy staging"), [])
        self.assertEqual(errs("b summarize slow queries v2 // x"), [])

    def test_unknown_verb(self):
        self.assertTrue(errs("b frobnicate the thing"))

    def test_unknown_code(self):
        self.assertTrue(errs("DONE fix login"))

    def test_unknown_field(self):
        self.assertTrue(errs("done fix | zzz: 1"))

    def test_error_needs_at_and_e(self):
        self.assertTrue(errs("error fix crash"))
        self.assertTrue(errs("error fix crash | at: a.ts:1"))
        self.assertEqual(errs("error fix crash | at: a.ts:1 | e: boom"), [])

    def test_done_without_ver_warns(self):
        self.assertTrue(warns("done fix login 500 | f: a.ts:1"))

    def test_backticks_are_errors(self):
        self.assertTrue(errs("`done fix x | ver: y`"))

    def test_ask_needs_options(self):
        self.assertTrue(errs("ASK which one?"))
        self.assertEqual(errs("ASK which | a) x b) y | rec:a"), [])
        self.assertTrue(warns("ASK which | a) x b) y"))

    def test_risky_without_go_warns(self):
        self.assertTrue(warns("b deploy prod #shop"))
        self.assertTrue(warns("b del old data db"))
        self.assertTrue(warns("b undo last commit shared"))
        self.assertTrue(warns("b change users.email unique db prod"))
        self.assertTrue(warns("b pub post"))
        self.assertTrue(warns("b deploy prod #shop rb:previous build"), "still no go")
        self.assertEqual(warns("b deploy prod #shop rb:previous build ; go"), [])
        self.assertEqual(warns("b deploy staging #shop"), [])

    def test_dep_prod_needs_rollback(self):
        self.assertTrue(any("rb:" in w for w in warns("b deploy prod #shop ; go")))

    def test_ask_about_risky_is_fine(self):
        self.assertEqual(warns("ASK deploy prod | a) go b) no | rec:b"), [])

    def test_invented_abbreviation_warns(self):
        self.assertTrue(warns("done fix | f: a.ts:1 | ver: tstng mgr done"))

    def test_secrets_are_errors(self):
        for m in ["b fix login | api key sk-ant-api03-abcdefghijklmnop1234",
                  "done x | ver: used AKIAIOSFODNN7EXAMPLE",
                  "b run deploy token ghp_abcdefghijklmnopqrstuvwxyz0123456789",
                  "b fix db password=hunter22secret",
                  "b fix x -----BEGIN RSA PRIVATE KEY-----",
                  "b call api Authorization: Bearer abcdefghijklmnopqrstuvwxyz123456",
                  "b pay with " + "sk_" + "live_" + "abcdefghijklmnopqrstuvwx"]:
            self.assertTrue(any("secret" in e for e in errs(m)), m)

    def test_secret_locations_are_fine(self):
        self.assertEqual(errs("b fix login | env: STRIPE_KEY in vault"), [])
        self.assertEqual(errs("b fix flaky test tok:50k t:10m"), [])


class RepoTests(unittest.TestCase):
    def make_repo(self):
        t = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, t)
        d = os.path.join(t, "r")
        shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns(".git", "bench", "__pycache__", ".private-names"))
        pathlib.Path(d, ".private-names").write_text("acmecorp\n~ownerhandle\n")
        return d

    def test_real_repo_is_clean(self):
        self.assertEqual(lint.lint_repo(ROOT), ([], []))

    def test_fixture_is_clean(self):
        self.assertEqual(lint.lint_repo(self.make_repo())[0], [])

    def test_core_too_long(self):
        d = self.make_repo()
        with open(os.path.join(d, "core.md"), "a") as f: f.write("x" * 1000)
        self.assertTrue(any("1000" in e for e in lint.lint_repo(d)[0]))

    def test_version_mismatch(self):
        d = self.make_repo()
        p = os.path.join(d, "pt/BREVE.md")
        pathlib.Path(p).write_text(pathlib.Path(p).read_text().replace("B3", "B2", 1))
        self.assertTrue(any("version" in e for e in lint.lint_repo(d)[0]))

    def test_adapter_drift(self):
        d = self.make_repo()
        p = os.path.join(d, "adapters/AGENTS.md")
        pathlib.Path(p).write_text(pathlib.Path(p).read_text().replace("in one line", "in a line"))
        self.assertTrue(any("AGENTS.md" in e for e in lint.lint_repo(d)[0]))

    def test_broken_link(self):
        d = self.make_repo()
        with open(os.path.join(d, "README.md"), "a") as f: f.write("\n[x](nope.md)\n")
        self.assertTrue(any("nope.md" in e for e in lint.lint_repo(d)[0]))

    def test_personal_and_gitignored_files_are_skipped(self):
        d = self.make_repo()
        pathlib.Path(d, ".personal-breve.md").write_text("see acmecorp /Users/ownerhandle/x")
        pathlib.Path(d, "scratch.txt").write_text("acmecorp")
        with open(os.path.join(d, ".gitignore"), "a") as f: f.write("scratch.txt\n")
        self.assertEqual(lint.lint_repo(d)[0], [])

    def test_private_name(self):
        d = self.make_repo()
        with open(os.path.join(d, "README.md"), "a") as f: f.write("\nused at AcmeCorp\n")
        self.assertTrue(any("private" in e for e in lint.lint_repo(d)[0]))

    def test_agustinnb_only_in_urls(self):
        d = self.make_repo()
        with open(os.path.join(d, "README.md"), "a") as f:
            f.write("\nsee https://github.com/ownerhandle/breve\n")
        self.assertEqual(lint.lint_repo(d)[0], [])
        with open(os.path.join(d, "README.md"), "a") as f: f.write("\nby ownerhandle\n")
        self.assertTrue(any("private" in e for e in lint.lint_repo(d)[0]))


if __name__ == "__main__":
    unittest.main()
