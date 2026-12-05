"""Offline sensor timing hypothesis analysis. Never sends robot commands."""
import argparse
import json
from pathlib import Path
MAX_BYTES=2*1024*1024
MAX_EVENTS=5000
METHODS=("get_rt_clean_detail","get_clean_detail")
MIN_UTC_MS=1577836800000
MAX_UTC_MS=4102444800000
def integer(value,lo=0,hi=2**63-1):
    return type(value) is int and lo<=value<=hi
def read_capture(path):
    with open(path,"rb") as stream:
        raw=stream.read(MAX_BYTES+1)
    if len(raw)>MAX_BYTES:raise ValueError("Capture exceeds limit")
    return json.loads(raw)
def analyze(capture):
    if not isinstance(capture,dict) or set(capture)-{"method","received_at_ms","session_start_ms","result","anchors"}:
        raise ValueError("Invalid capture envelope")
    method=capture.get("method")
    received=capture.get("received_at_ms")
    start=capture.get("session_start_ms")
    if method not in METHODS or not integer(received,MIN_UTC_MS,MAX_UTC_MS):
        raise ValueError("Invalid method or receipt time")
    if start is not None and not integer(start,MIN_UTC_MS,received):
        raise ValueError("Invalid session start")
    result=capture.get("result")
    if not isinstance(result,dict) or not isinstance(result.get("events"),list) or len(result["events"])>MAX_EVENTS:
        raise ValueError("Invalid or oversized event list")
    rows=[]
    for index,event in enumerate(result["events"]):
        if not isinstance(event,dict) or not integer(event.get("i"),0,2**31-1) or not integer(event.get("t")):
            raise ValueError("Invalid i/t field")
        payload=event.get("e")
        keys=sorted(k for k in payload if isinstance(k,str) and k.isascii() and k.isdecimal() and len(k)<=12) if isinstance(payload,dict) else []
        rows.append({"index":index,"i":event["i"],"t":event["t"],"numeric_payload_keys":keys[:64]})
    anchors=capture.get("anchors",[])
    if not isinstance(anchors,list) or len(anchors)>64:raise ValueError("Invalid anchors")
    for a in anchors:
        if not isinstance(a,dict) or set(a)!={"index","utc_ms","uncertainty_ms"} or not integer(a["index"],0,len(rows)-1) or not integer(a["utc_ms"],MIN_UTC_MS,received) or not integer(a["uncertainty_ms"],1,60000):
            raise ValueError("Invalid anchor")
    if len({a["index"] for a in anchors})!=len(anchors):raise ValueError("Duplicate anchor")
    candidates={"unix_seconds":lambda t:t*1000,"unix_milliseconds":lambda t:t}
    if start is not None:
        candidates.update(session_elapsed_seconds=lambda t:start+t*1000,session_elapsed_milliseconds=lambda t:start+t)
    hypotheses=[]
    for name,convert in candidates.items():
        times=[convert(row["t"]) for row in rows]
        errors=[abs(times[a["index"]]-a["utc_ms"]) for a in anchors]
        compatible=bool(rows) and all(MIN_UTC_MS<=t<=received+1000 for t in times)
        if name.startswith("session_"):compatible=compatible and all(t>=start for t in times)
        hypotheses.append({"interpretation":name,"range_compatible":compatible,"anchor_count":len(anchors),"anchor_errors_ms":errors,"anchors_compatible":bool(anchors) and all(err<=a["uncertainty_ms"] for err,a in zip(errors,anchors))})
    ts=[r["t"] for r in rows]
    return {"method":method,"received_at_ms":received,"event_count":len(rows),"rows":rows,"ordering":{"nondecreasing":all(a<=b for a,b in zip(ts,ts[1:])),"adjacent_ties":sum(a==b for a,b in zip(ts,ts[1:]))},"hypotheses":hypotheses,"occurrence_time_verified":False,"bumper_identity_verified":False,"limitations":["Range or anchor compatibility is not proof of timestamp semantics.","An event kind must be independently correlated with a physical sensor observation.","Array index is not chronological or unique event identity.","Unknown event kinds must remain unknown."]}
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture",type=Path)
    args=parser.parse_args()
    print(json.dumps(analyze(read_capture(args.capture)),indent=2,allow_nan=False))
if __name__=="__main__":main()
