"""Regression checks for the study design. Synthetic placeholders are never results."""
import csv
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class CheckStudy(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)

    def cli(self, out, *args, valid=True):
        result = subprocess.run([sys.executable, "-B", HERE / "build.py", "--out", out, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, valid, result.stderr)

    def test_pilot(self):
        out = self.tmp / "copy"
        self.cli(out)
        for f in out.rglob("*"):
            if f.is_file():
                self.assertEqual(f.read_bytes(), (HERE / f.relative_to(out)).read_bytes())
        self.cli(out, valid=False)
        old = read(HERE / "pilot.csv")
        self.assertEqual(Counter(x["original_ai_label"] for x in old),
                         {"possible_gain": 6, "similar": 5, "possible_overreach": 1})
        self.assertEqual([x["case_id"] for x in old if x["text_only_en"] == x["informed_en"]],
                         ["B07", "B08", "B11"])
        words = lambda text: re.findall(r"[a-z0-9]+", text.lower())
        changed = [x for x in old if x["text_only_en"] != x["informed_en"]]
        self.assertEqual(len(changed), 9)
        self.assertEqual([x["case_id"] for x in changed
                          if words(x["text_only_en"]) == words(x["informed_en"])], ["B12"])
        self.assertEqual(old[-1]["text_only_en"] + "!", old[-1]["informed_en"])
        keys = read(out / "pilot_packets/operator_key.csv")
        self.assertEqual(len(keys), 24)
        for i in [1, 2]:
            group = [k for k in keys if k["packet_id"] == f"P0{i}"]
            self.assertEqual(Counter(k["condition"] for k in group), {"I": 6, "T": 6})
            rec = read(out / f"pilot_packets/recipient_0{i}.csv")
            self.assertEqual({r["item_id"] for r in rec}, {k["item_id"] for k in group})
            self.assertTrue(all(set(r) == {"item_id","translation_en"} for r in rec))

    def test_masking(self):
        index = {x["case_id"]:x for x in read(HERE / "cases.csv")}
        key = {x["case_id"]:x for x in read(HERE / "scoring_key.csv")}
        inputs = read(HERE / "prompts.csv")
        self.assertEqual((len(inputs), len({x["prompt_id"] for x in inputs})), (48,44))
        for row in inputs:
            c, arm, msg = row["case_id"], row["condition"], row["prompt"]
            self.assertTrue(msg.endswith("Message: " + index[c]["source_zh"]))
            self.assertEqual(index[c]["context_zh"] in msg, arm != "A")
            self.assertEqual(key[c]["intent_zh"] in msg, arm == "C")
            self.assertNotIn(key[c]["intent_en"], msg)

    def test_three_way(self):
        out = self.tmp / "new"
        stub = self.tmp / "stub.csv"
        rows = read(HERE / "run_template.csv")
        with stub.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(["prompt_id", "translation_en"])
            for i, row in enumerate(rows):
                w.writerow([row["prompt_id"], "TEST " + row["prompt_id"]])
        self.cli(out, "--responses", stub)
        mapping = read(out / "operator_key.csv")
        prompts = {(r["case_id"],r["condition"]):r["prompt_id"] for r in read(HERE / "prompts.csv")}
        lookup = {r["item_id"]:r for r in mapping}
        self.assertEqual(len(lookup), 72)
        self.assertEqual(Counter((r["case_id"],r["condition"]) for r in mapping),
                         {k: (1 if k[0][:3] + "x" in {j[0] for j in prompts} else 2) for k in prompts})
        for i in range(1,7):
            rec = read(out / f"recipient_0{i}.csv")
            self.assertEqual(len(rec), 12)
            self.assertTrue(all(set(r) == {"item_id","translation_en"} for r in rec))
            items = [lookup[row["item_id"]] for row in rec]
            self.assertEqual({k["packet_id"] for k in items}, {f"R0{i}"})
            self.assertEqual(len({k["case_id"][:3] for k in items}), 12)
            self.assertEqual(Counter(k["condition"] for k in items), {"A":4,"B":4,"C":4})
            for k, row in zip(items, rec):
                self.assertEqual(row["translation_en"], "TEST " + prompts[k["case_id"],k["condition"]])

    def test_malformed(self):
        out = self.tmp / "bad"
        stub = self.tmp / "bad.csv"
        template = (HERE / "run_template.csv").read_text(encoding="utf-8")
        filled = template.replace(',""', ',"TEST"')
        for bad in (template, filled + filled.splitlines()[1], filled.replace(',"TEST"', ',"=1+1"', 1),
                    "\n".join(filled.splitlines()[:-1])):
            stub.write_text(bad, encoding="utf-8")
            self.cli(out, "--responses", stub, valid=False)
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
