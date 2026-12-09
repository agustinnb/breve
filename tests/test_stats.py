import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from stats import collect, summary


def line(role, text):
    return json.dumps({"type": role, "message": {"role": role, "content": text if role == "user" else [{"type": "text", "text": text}]}})


class StatsTests(unittest.TestCase):
    def test_counts_and_no_content(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.jsonl"), "w") as f:
                f.write("\n".join([
                    line("user", "b fix login 500"), line("assistant", "done fix login | f: a.ts:1 | ver: ok"),
                    line("user", "b deploy prod"), line("assistant", "ASK deploy prod needs go | a) go b) no | rec:b"),
                    line("assistant", "error test | at: a:1 | e: boom"), line("assistant", "PART x | left: y"),
                    line("user", "hello"), line("assistant", "Sure, here is a long normal answer to your question."),
                    line("assistant", "done with that, let me look"), "not json"]))
            c = collect([os.path.join(d, "*.jsonl")])
            s = summary(c)
        self.assertEqual(c["orders"], 2)
        self.assertEqual(c["replies"], {"done": 1, "ASK": 1, "error": 1, "PART": 1})
        self.assertEqual(c["plain_n"], 2)
        self.assertIn("BREVE messages: 6", s)
        self.assertIn("ASK: 25%", s)
        self.assertIn("error: 25%", s)
        self.assertNotIn("secret", s)


if __name__ == "__main__":
    unittest.main()
