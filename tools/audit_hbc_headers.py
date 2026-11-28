"""Offline Hermes v96 header/boundary audit. No VM execution.
Optional opcode format JSON: list of format strings ordered by opcode,
independently obtained from a version-matched public reference.
"""
import argparse
import hashlib
import json
import struct
from collections import Counter
from pathlib import Path

def audit(data, formats=None):
    if len(data)<128 or struct.unpack_from("<Q",data)[0]!=0x1f1903c103bc1fc6:
        raise ValueError("Not a Hermes bundle")
    version=struct.unpack_from("<I",data,8)[0]
    length=struct.unpack_from("<I",data,32)[0]
    count=struct.unpack_from("<I",data,40)[0]
    if version!=96 or length!=len(data) or count>(len(data)-128)//16:
        raise ValueError("Unexpected version, length or header count")
    overflow=[]
    errors=[]
    observed=Counter()
    complete=0
    widths=None
    if formats is not None:
        if not isinstance(formats,list) or not formats or any(not isinstance(x,str) or any(c not in "BbHIid" for c in x) for x in formats):
            raise ValueError("Invalid operand formats")
        widths=[1+struct.calcsize("<"+x) for x in formats]
    for i in range(count):
        a,c,d,e=struct.unpack_from("<4I",data,128+16*i)
        start,size=a&0x1ffffff,c&0x7fff
        if e&0x20000000:
            offset=(a&0xffff)|((d&0xffff)<<16)
            if offset>len(data)-28:
                errors.append(i)
                continue
            start,_,size,*_=struct.unpack_from("<7I",data,offset)
            overflow.append(dict(id=i,header_offset=offset,code_offset=start,byte_count=size))
        if not size or start<128+16*count or start+size>len(data):
            errors.append(i)
            continue
        if widths is not None:
            p=start
            end=start+size
            while p<end:
                op=data[p]
                if op>=len(widths) or p+widths[op]>end:
                    break
                observed[op]+=1
                p+=widths[op]
            if p!=end:
                errors.append(i)
                continue
        complete+=1
    return dict(sha256=hashlib.sha256(data).hexdigest(),version=version,functions=count,
                validated_headers_or_boundaries=complete,boundary_walk=widths is not None,
                errors=errors,overflow_headers=overflow,instructions=sum(observed.values()),
                distinct_observed_opcodes=len(observed))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bundle",type=Path)
    p.add_argument("--formats",type=Path)
    a=p.parse_args()
    if a.bundle.stat().st_size>256*1024*1024:
        p.error("Bundle exceeds offline audit size limit")
    result=audit(a.bundle.read_bytes(),json.loads(a.formats.read_text()) if a.formats else None)
    print(json.dumps(result,indent=2))
    raise SystemExit(bool(result["errors"]))
