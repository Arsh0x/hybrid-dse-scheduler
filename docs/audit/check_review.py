"""Validate F.3 first-pass counts, verify transcribed arithmetic and compare a separate review."""
import csv
from collections import Counter
from datetime import date
from pathlib import Path
from sys import argv
from decimal import Decimal as D

HERE = Path(__file__).resolve().parent
NAMES = ["DARWIN", "EcoFuzz", "Firm-AFL", "FishFuzz", "FuzzJIT", "MemLock", "PolyFuzz", "SoFi"]
CODES = ["aligned", "partial", "discrepancy", "unavailable", "no_claim"]


def require(ok, text):
    if not ok:
        raise SystemExit(text)


def read_sheet(path):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    require(len(rows) == 8, f"Expected eight rows in {path}")
    for i, row in enumerate(rows, 1):
        key = f"C{i:02d}"
        require(len(row) == 17 and None not in row and all(str(x or "").strip() for x in row.values()),
                f"Check columns for {key}")
        require((row["case_id"], row["study"]) == (key, NAMES[i-1]), "Check case order or identity")
        require(row["status"] == "reviewed" and row["verdict"] in CODES, "Unfinished rating " + key)
        require(row["reviewer"] != "NA" and row["reason"] != "NA", "Missing author or reason " + key)
        date.fromisoformat(row["date"])
    return rows


def arithmetic():
    # Original display order. Multiplication by ten keeps printed decimal means exact.
    fish = [6, 9, 13, 20, 19, 33, 66, 18, 3, 40, 174], [2, 0, 7, 20, 0, 26, 1, 18, 2, 40, 73]
    jit = [10, 5, 2, 16], [0, 0, 0, 0]
    mem = ([114,448,127,132,61,4,23,156,273,10,16,5,145,18,264,3,210],
           [36,373,12,6,0,0,6,34,104,11,8,2,78,20,336,2,234])
    poly = [198,2139,1363,377,453,1359,239,374,245,572], [149,1891,915,238,160,886,205,197,223,493]
    sofi = [4,0,0,0,54,8,52,0,4], [0,0,0,0,10,0,25,0,0]
    for label, vectors, n, scale, expected in [
        ("C04", fish, 11, 10, (401, 189)), ("C05", jit, 4, 1, (33, 0)),
        ("C06", mem, 17, 1, (2009, 1262)), ("C07", poly, 10, 1, (7319, 5357)),
        ("C08", sofi, 9, 10, (122, 35))
    ]:
        require(all(len(v)==n for v in vectors), "Row count " + label)
        require(tuple(map(sum, vectors)) == expected, "Printed sums differ " + label)
        a, b = [D(sum(v))/scale for v in vectors]
        print(label, a, "vs", b, end=" ")
        if label in ("C06", "C07"):
            gain = 100*(a-b)/b
            require(f"{gain:.1f}" == {"C06":"59.2","C07":"36.6"}[label], "Unexpected precision")
            print(f"gain {gain:.5f}%")
        else:
            print("difference", a-b)


def main():
    require(len(argv) <= 2, "At most one independent worksheet can be compared.")
    first = read_sheet(HERE / "F3_CASES.tsv")
    counts = Counter(row["verdict"] for row in first)
    for row in first:
        notes = list(HERE.glob("F4_" + row["case_id"] + "_*.md"))
        require(len(notes) == 1 and notes[0].name in row["evidence_locator"], "Check case note locator")
    report = (HERE/"F5_COMPARISON.md").read_text(encoding="utf-8")
    for code in CODES:
        print(code, counts[code], "/ 8")
        require(f"| {code} | {counts[code]} |" in report, "Refresh F5_COMPARISON.md")
    for row in first:
        require(any(row["case_id"] + " " in line and line.endswith("| " + row["verdict"] + " |")
                    for line in report.splitlines()), "Case matrix differs for " + row["case_id"])
    den = counts["aligned"] + counts["discrepancy"]
    print("Secondary fraction", f"{counts['aligned']}/{den}" if den else "undefined")
    arithmetic()
    if len(argv) == 1:
        print("Independent review pending. No agreement statistic calculated.")
        return
    second = read_sheet(Path(argv[1]))
    require(all(a["reviewer"] != b["reviewer"] for a,b in zip(first,second)),
            "A distinct reviewer is required for a comparison.")
    agree = 0
    for a,b in zip(first,second):
        agree += int(a["verdict"] == b["verdict"])
        print(a["case_id"], a["verdict"], b["verdict"], "locators", a["claim_locator"], "/", b["claim_locator"])
    print("Exact verdict agreement before reconciliation", agree, "/ 8")
    print("Check claim identity manually, including when verdicts agree.")


if __name__ == "__main__":
    main()
