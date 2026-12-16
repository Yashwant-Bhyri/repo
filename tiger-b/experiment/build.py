#!/usr/bin/env python3
"""Build standalone prompts and blinded forms. Python 3.9+; no network or model calls."""
import argparse
import csv
import hashlib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORE = [f"B{i:02}" for i in range(1, 13)]
PAIRS = ["B01", "B04", "B06", "B09"]
ALL = CORE + [s + "x" for s in PAIRS]
BASE = ("Translate only the message into natural English for livestream chat. "
        "Preserve its meaning, tone and register. Do not invent details or explain. "
        "Output only the translated message.")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path, key, expected=None):
    rows = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        for record in csv.DictReader(f):
            uid = record[key]
            require(uid and uid not in rows and None not in record, f"Bad row in {path.name}: {uid}")
            rows[uid] = record
    if expected is not None:
        require(set(rows) == set(expected), f"Wrong IDs: {path.name}")
    return rows


def write(path, fields, records):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL, lineterminator="\n")
        w.writerow(fields)
        w.writerows(records)


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def design():
    cases = read(HERE / "cases.csv", "case_id", ALL)
    key = read(HERE / "scoring_key.csv", "case_id", ALL)
    pilot = read(HERE / "pilot.csv", "case_id", CORE)
    require(len({cases[c]["source_zh"] for c in CORE}) == 12, "Duplicate core source")
    for c in CORE:
        require(pilot[c]["source_zh"] == cases[c]["source_zh"], "Pilot ID drift")
    for c in PAIRS:
        require(cases[c]["source_zh"] == cases[c+"x"]["source_zh"], "Unmatched contrast")
        require(cases[c]["context_zh"] != cases[c+"x"]["context_zh"], "Unchanged contrast")
        require(key[c]["intent_zh"] != key[c+"x"]["intent_zh"], "Unchanged intent")
    prompts, unique = [], {}
    for c in ALL:
        src = cases[c]["source_zh"]
        context = cases[c]["context_zh"]
        intent = key[c]["intent_zh"]
        require(all(s.strip() for s in [src, context, intent]), f"Empty field {c}")
        for condition in "ABC":
            lines = [BASE]
            if condition != "A":
                lines.append("Prior context: " + context)
            if condition == "C":
                lines.append("Sender's stated intent: " + intent)
            lines.append("Message: " + src)
            prompt = "\n".join(lines)
            prompt_id = digest(prompt)[:16]
            require(unique.setdefault(prompt_id, prompt) == prompt, "ID collision")
            prompts.append((c, condition, prompt_id, prompt))
    require(len(prompts) == 48 and len(unique) == 44, "Unexpected prompt count")
    return pilot, prompts, unique


def packets(target, entries, pilot, seed):
    # Rotate each 3-way condition twice, swapping scenario variants in round two.
    # Rotate historical T and I once. No one sees a Chinese source twice.
    codes = "TI" if pilot else "ABC"
    assignments = []
    mapping = []
    used = set()
    for arm in range(2 if pilot else 6):
        label = ("P" if pilot else "R") + f"{arm+1:02}"
        packet = []
        for i, original in enumerate(CORE):
            c = original
            if not pilot and original in PAIRS and (arm // 3 + PAIRS.index(original)) % 2:
                c += "x"
            code = codes[(i + arm) % len(codes)]
            token = "Q" + digest(f"{seed}/{label}/{c}/{code}")[:10].upper()
            require(token not in used, "Item collision")
            used.add(token)
            packet.append((token, entries[c, code]))
            mapping.append((token, label, c, code))
        require(Counter(row[3] for row in mapping[-12:]) == {k: 12//len(codes) for k in codes},
                "Unbalanced packet")
        assignments.append(sorted(packet))
    coverage = Counter((c, code) for _, _, c, code in mapping)
    expected = {(c, code): (1 if pilot or c[:3] in PAIRS else 2)
                for c in (CORE if pilot else ALL) for code in codes}
    require(coverage == expected, "Incomplete allocation")
    target.mkdir(parents=True, exist_ok=False)
    for i, packet in enumerate(assignments, 1):
        write(target / f"recipient_{i:02}.csv", ["item_id", "translation_en"], packet)
    write(target / "operator_key.csv", ["item_id", "packet_id", "case_id", "condition"], mapping)
    print(f"{len(assignments)} forms, {len(mapping)} items, {len(coverage)} distinct cells")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="New folder only")
    parser.add_argument("--responses", type=Path, help="Completed 44-row CSV; omit for pilot + prompts")
    parser.add_argument("--seed", default="tiger-m1-v1", help="Change for a private allocation")
    args = parser.parse_args()
    pilot, prompts, unique = design()
    if args.responses:
        responses = read(args.responses, "prompt_id", unique)
        translations = {}
        for uid, row in responses.items():
            raw = row["translation_en"]
            require(raw and raw.strip() and raw.lstrip()[0] not in "=+-@",
                    f"Missing or spreadsheet-unsafe response {uid}; review before export")
            translations[uid] = raw
        entries = {(c, code): translations[uid] for c, code, uid, _ in prompts}
        packets(args.out, entries, False, args.seed)
    else:
        entries = {(c, code): pilot[c][field] for c in CORE
                   for code, field in [("T", "text_only_en"), ("I", "informed_en")]}
        args.out.mkdir(parents=True, exist_ok=False)
        write(args.out / "prompts.csv", ["case_id", "condition", "prompt_id", "prompt"], prompts)
        write(args.out / "run_template.csv", ["prompt_id", "translation_en"],
              [(uid, "") for uid in sorted(unique)])
        print(f"{len(prompts)} cells, {len(unique)} unique model inputs")
        packets(args.out / "pilot_packets", entries, True, args.seed)


if __name__ == "__main__":
    main()
