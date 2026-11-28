"""Hermes v96 static normal-flow audit (not a VM or semantic decompiler)."""
import argparse, collections, hashlib, json, struct
from pathlib import Path
from inventory_hbc_extended import FMTS

JUMPS = set(range(142,192))
CLOSURES = {100,101,102,103,104,105,137,138}
DIRECT = {82,88}
TERMINAL = {0,92,95,136}

def flow(data):
    if len(data)<128 or struct.unpack_from('<QI',data)!=(0x1f1903c103bc1fc6,96):
        raise ValueError('Hermes v96 only')
    n=struct.unpack_from('<I',data,40)[0]
    if struct.unpack_from('<I',data,32)[0]!=len(data) or n>(len(data)-128)//16:
        raise ValueError('invalid header')
    formats=[struct.Struct('<'+s) for s in FMTS]
    counts=collections.Counter(); problems=[]; details=[]
    for i in range(n):
        a,c,d,e=struct.unpack_from('<4I',data,128+16*i)
        start,size=a&0x1ffffff,c&0x7fff
        if e&0x20000000:
            ext=(a&0xffff)|((d&0xffff)<<16)
            if ext+28>len(data):problems.append([i,'extended_header']);continue
            start,_,size,*_=struct.unpack_from('<7I',data,ext)
        if size==0 or start<128+16*n or start+size>len(data):problems.append([i,'bounds']);continue
        ins={};p=start;end=start+size
        while p<end:
            op=data[p]
            if op>=len(formats) or p+1+formats[op].size>end:break
            q=formats[op];ins[p-start]=(op,q.unpack_from(data,p+1),p+1+q.size-start);p+=1+q.size
        if p!=end:problems.append([i,'decode']);continue
        counts['functions']+=1;counts['instructions']+=len(ins)
        successors={};leaders={0};local=collections.Counter()
        for off,(op,v,nxt) in ins.items():
            targets=[]
            if op in JUMPS:
                targets=[off+v[0]];local['relative_branches']+=1
                if op in (150,151):local['generator_resume_sites']+=1
                if op not in (142,143,150,151) and nxt<size:targets.append(nxt)
            elif op==133:
                _,rel,default,lo,hi=v;tab=(start+off+rel+3)&~3
                count=hi-lo+1;local['switch_sites']+=1
                if not 0<count<=100000 or tab+4*count>len(data):problems.append([i,off,'switch_bounds'])
                else:
                    targets=[off+default]+[off+x[0] for x in struct.iter_unpack('<i',data[tab:tab+4*count])];local['switch_entries']+=count
            elif op not in TERMINAL and nxt<size:targets=[nxt]
            if op in JUMPS or op==133 or op in TERMINAL:
                leaders.update(t for t in targets if t in ins)
                if nxt<size:leaders.add(nxt)
            for t in targets:
                if t not in ins:problems.append([i,off,'invalid_target',t]);local['invalid_targets']+=1
            successors[off]=set(t for t in targets if t in ins)
            if op in DIRECT|CLOSURES:
                local['direct_calls' if op in DIRECT else 'closure_refs']+=1
                if v[-1]>=n:problems.append([i,off,'invalid_function_id',v[-1]])
        seen=set();stack=[0]
        while stack:
            off=stack.pop()
            if off in seen:continue
            seen.add(off);stack.extend(successors[off]-seen)
        local['normal_flow_unreached_instructions']=len(ins)-len(seen)
        local['basic_block_candidates']=len(leaders)
        counts.update(local)
        if local['normal_flow_unreached_instructions']:counts['functions_with_normal_flow_gaps']+=1
        details.append(dict(function=i,**local))
    return dict(sha256=hashlib.sha256(data).hexdigest(),counts=dict(counts),problems=problems,functions=details)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('bundle',type=Path);p.add_argument('--summary',action='store_true');a=p.parse_args()
    if a.bundle.stat().st_size>256*1024*1024:p.error('bundle too large')
    r=flow(a.bundle.read_bytes())
    if a.summary:del r['functions']
    print(json.dumps(r,indent=2));raise SystemExit(bool(r['problems']))
