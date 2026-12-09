import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from exp import expand


class ExpTests(unittest.TestCase):
    def test_order_en(self):
        self.assertEqual(
            expand("b fix login 500 #shop staging | ~db !test %npm test"),
            "Fix login 500 staging. Project: shop. Avoid: database. Must: test. Verify with: npm test.")

    def test_order_es(self):
        self.assertEqual(
            expand("b fix login 500 #shop staging | ~db !test %npm test", "es"),
            "Arreglar login 500 staging. Proyecto: shop. Evitar: base de datos. Obligatorio: test. Verificar con: npm test.")

    def test_chain(self):
        self.assertEqual(expand("b test then deploy staging else status"),
                         "Test. Then, only if the previous step succeeded: Deploy staging. "
                         "Then, only if the previous step failed: Status.")

    def test_limits(self):
        out = expand("b fix flaky test *3 t:10m $:2 tok:50k v2").lower()
        for s in ("at most 3 attempts", "timeout 10m", "budget $2", "50k tokens", "up to 5 lines"):
            self.assertIn(s, out)

    def test_bare_go(self):
        self.assertEqual(expand("go"), "Approved, continue.")

    def test_reply_ok(self):
        self.assertEqual(expand("done fix login 500 | f: app/auth.ts:42 | ver: npm test 118/118 | conf:h"),
                         "Done and verified: fix login 500. Files: app/auth.ts:42. Verified by: npm test 118/118. Confidence: high.")

    def test_reply_err(self):
        self.assertEqual(expand("error test | at: a.ts:18 | e: boom"),
                         "Failed: test. Failed at: a.ts:18. Error: boom.")

    def test_reply_ask(self):
        self.assertEqual(expand("ASK toggle | a) header b) system only | rec:b"),
                         "Decision needed: toggle. Options: a) header b) system only. Recommended: b.")

    def test_reply_es(self):
        self.assertEqual(expand("BLK fix x | e: budget", "es"), "Bloqueado: fix x. Error: budget.")

    def test_spanish_verb_input(self):
        self.assertTrue(expand("b arreglar tipos").startswith("Fix tipos"))

    def test_b3_verbs(self):
        for m, start in [("b change x", "Change x"), ("b del x", "Remove x"), ("b move x", "Move/rename x"),
                         ("b review x", "Review x"), ("b pause x", "Pause x"), ("b pub post", "Publish post")]:
            self.assertTrue(expand(m).startswith(start), m)

    def test_modifiers(self):
        out = expand("b fix login dry ro ?? ^1 v-")
        for s in ("Say what you would do", "Read-only", "Unsure", "Priority 1", "only on failure"):
            self.assertIn(s, out)

    def test_comment_ignored(self):
        self.assertEqual(expand("b fix login // note to self"), "Fix login.")

    def test_done_without_ver_is_partial(self):
        self.assertEqual(expand("done fix x | f: a.ts:1"), "Done, not verified (counts as partial): fix x. Files: a.ts:1.")

    def test_noop_and_ack(self):
        self.assertEqual(expand("NOOP fix x | why: already fixed"), "Nothing to do: fix x. Reason: already fixed.")
        self.assertEqual(expand("ACK fix x | eta: 5m"), "Received, working on it: fix x. Time left: 5m.")

    def test_header_block(self):
        self.assertEqual(expand("b #shop ~db\n fix a\n fix b"),
                         "For all: Project: shop. Avoid: database. Then: Fix a. Then: Fix b.")

    def test_plain_verbs(self):
        for m, start in [("b refactor x", "Refactor x"), ("b summarize x", "Summarize x"), ("b research x", "Research x"),
                         ("b clean x", "Clean up x"), ("b status", "Status"), ("b deploy x", "Deploy x")]:
            self.assertTrue(expand(m).startswith(start), m)

    def test_old_short_names_still_read(self):
        self.assertTrue(expand("b dep stg").startswith("Deploy"))

    def test_v0_reply_is_bare(self):
        self.assertEqual(expand("b fix types v0"), "Fix types. Reply: the bare result, no code, no fields.")

    def test_deterministic(self):
        m = "b rev pr 31 #api v2 @s"
        self.assertEqual(expand(m), expand(m))


if __name__ == "__main__":
    unittest.main()
