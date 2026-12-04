#!/usr/bin/env python3
import json,sys
from pathlib import Path
H=Path(__file__).resolve().parent
def main():
    f=[]; r=json.loads((H/"RESULT.json").read_text()); rows=[json.loads(l) for l in (H/"rows.jsonl").read_text().splitlines()]
    if r["attempted"]!=len(rows): f.append("attempted")
    if r["answered"]!=sum(1 for x in rows if not x["error"]): f.append("answered")
    if r["parseable"]!=sum(1 for x in rows if x["prediction"] is not None): f.append("parseable")
    if r["credit_blocked"]!=82: f.append("credit")
    if r["projected_400_usd"]<4.0: f.append("projection")
    if r["mean_cell_accuracy_parseable"]<0 or r["mean_cell_accuracy_parseable"]>1: f.append("cell acc")
    if r.get("exact_parseable")!=29: f.append("exact parseable")
    print(json.dumps({"answered":r["answered"],"parseable":r["parseable"],"cost":r["spend_usd"],
                      "cost_per_answered":r["cost_per_answered_usd"],"projected_400":r["projected_400_usd"],
                      "shape_match":r["shape_match_parseable"],"cell_acc":r["mean_cell_accuracy_parseable"],"fails":f},indent=1))
    print("PASS" if not f else "FAIL"); return 0 if not f else 1
if __name__=="__main__": sys.exit(main())
