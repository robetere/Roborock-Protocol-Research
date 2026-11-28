"""Offline grouping by exact decoded JSON content, not semantic equivalence.

Fingerprints and site metadata are local review aids. Default output is summary only.
"""
import argparse, collections, json
from pathlib import Path
from inventory_hbc_extended import scan

def group(rows, key):
    groups=collections.defaultdict(list)
    for row in rows:
        groups[row[key]].append({k:row[k] for k in ("function","offset","kind","name","assignment_offset","entries","bucket")})
    return list(groups.values())

def statistics(groups):
    return dict(groups=len(groups),repeated_groups=sum(len(g)>1 for g in groups),
        additional_sites=sum(len(g)-1 for g in groups),largest_group=max(map(len,groups),default=0),
        groups_with_distinct_names=sum(len({r["name"] for r in g if r["name"] is not None})>1 for g in groups))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bundle",type=Path);p.add_argument("--sites",action="store_true")
    a=p.parse_args()
    if a.bundle.stat().st_size>256*1024*1024:p.error("Bundle too large")
    d=scan(a.bundle.read_bytes(),include_fingerprints=True)
    unordered=group(d["rows"],"content_fingerprint")
    ordered=group(d["rows"],"ordered_fingerprint")
    result=dict(sha256=d["sha256"],sites=len(d["rows"]),ordered=statistics(ordered),unordered=statistics(unordered),
        by_kind={k:statistics([g for g in unordered if g[0]["kind"]==k]) for k in ("integer","string","other")},
        errors=d["errors"],literal_errors=d["literal_errors"])
    if a.sites:result["site_groups"]=unordered
    print(json.dumps(result,indent=2))
    raise SystemExit(bool(d["errors"] or d["literal_errors"]))
