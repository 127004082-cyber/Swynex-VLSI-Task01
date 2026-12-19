import csv
from pathlib import Path
p = Path(__file__).resolve().parent
def logic(r):
    v = [r.get(k, "") for k in ("reset","enable","input_a","input_b")]
    if any(x is None or x == "" for x in v): return "MISSING_INPUT"
    if any(x not in ("0","1") for x in v): return "CONSTRAINT_VIOLATION"
    return str(int(v[0] == "0" and all(x == "1" for x in v[1:])))
tests = [
 ("T01","Normal input",dict(reset="0",enable="1",input_a="1",input_b="1"),"1"),
 ("T02","Missing or empty input",dict(reset="0",enable="1",input_a="",input_b="1"),"MISSING_INPUT"),
 ("T03","Constraint violation",dict(reset="0",enable="1",input_a="2",input_b="1"),"CONSTRAINT_VIOLATION")]
with (p/"validation-results.csv").open("w",newline="") as f, (p/"validation-log.txt").open("w") as log:
    w=csv.writer(f)
    w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
    log.write("Local Python reference model; synthetic cases, not HDL simulation.\n")
    for tid,name,r,expected in tests:
        observed=logic(r)
        result="PASS" if observed==expected else "FAIL"
        w.writerow([tid,name,expected,observed,result,"validation-log.txt: "+tid])
        log.write(f"{tid} inputs={r} expected={expected} observed={observed} result={result}\n")
    with (p/"practice-data.csv").open(newline="") as src:
        for r in csv.DictReader(src):
            obs=logic(r)
            result="PASS" if obs==r["expected_output"] else "FAIL"
            log.write(f"{r['case_id']} expected={r['expected_output']} observed={obs} {result}\n")
