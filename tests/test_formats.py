import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bench"))
from formats import parse, to_json, to_yaml


class FormatsTests(unittest.TestCase):
    def test_parse_order(self):
        self.assertEqual(parse("b fix login 500 #shop staging | ~db %npm test"),
                         {"verb": "fix", "object": "login 500 staging", "project": "shop", "avoid": ["db"], "verify": "npm test"})

    def test_parse_fields_and_flags(self):
        self.assertEqual(parse("b fix x *3 t:10m v2 ro"),
                         {"verb": "fix", "object": "x", "tries": 3, "t": "10m", "reply": "v2", "flags": ["ro"]})

    def test_chain(self):
        self.assertEqual(parse("b test then deploy staging else status"),
                         {"steps": [{"verb": "test", "object": ""}, {"when": "then", "verb": "deploy", "object": "staging"},
                                    {"when": "else", "verb": "status", "object": ""}]})

    def test_json_is_compact(self):
        self.assertEqual(to_json({"verb": "fix", "object": "x"}), '{"verb":"fix","object":"x"}')

    def test_yaml(self):
        self.assertEqual(to_yaml({"verb": "fix", "object": "x", "avoid": ["db", "api"], "tries": 3}),
                         "verb: fix\nobject: x\navoid:\n- db\n- api\ntries: 3")


if __name__ == "__main__":
    unittest.main()
