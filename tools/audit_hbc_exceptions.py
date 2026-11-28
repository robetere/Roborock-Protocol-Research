"""Offline Hermes v96 exception table and conservative local constant audit."""
import argparse, collections, hashlib, json, struct
from pathlib import Path
from inventory_hbc_extended import FMTS

FORMATS=[struct.Struct('<'+s) for s in FMTS]
JUMPS=set(range(142,192))
WRITES={59,60,63,64,65,66,67}
LOADS={110,111,112,115,116,119,120,121,122}
# These instructions do not overwrite a register. Other unmodelled operations
# clear all tracked facts; no JS coercions or execution is attempted.
PRESERVE=WRITES|{68,69,70,74,42,43,44,45,97,98,99}

def local_writes(ins, leaders):
    facts={}; objects={}; out=[]; prev=None
    for off,(op,v,nxt) in ins.items():
        if off in leaders:facts.clear();objects.clear()
        if op in LOADS:
            facts[v[0]]=(off,op);objects.pop(v[0],None)
        elif op in (8,9):
            old=facts.get(v[1]);obj=objects.get(v[1]);facts.pop(v[0],None);objects.pop(v[0],None)
            if old is not None:facts[v[0]]=old
            if obj is not None:objects[v[0]]=obj
        elif op==3:
            facts.pop(v[0],None);objects[v[0]]=off
        elif op in PRESERVE:
            if op in WRITES and v[1] in facts:
                origin,kind=facts[v[1]]
                out.append(dict(offset=off,constant_offset=origin,constant_opcode=kind,adjacent=origin==prev,object_origin=objects.get(v[0])))
            # A write has no register destination, but the object may escape.
            # Retain primitive register facts; drop object identity if written as a value.
            if op in WRITES and v[1] in objects:
                escaped=objects[v[1]];objects={k:o for k,o in objects.items() if o!=escaped}
            elif op not in WRITES:
                objects.clear()
        else:
            facts.clear();objects.clear()
        prev=off
    return out

def audit(data):
    if len(data)<128 or struct.unpack_from('<QI',data)!=(0x1f1903c103bc1fc6,96):raise ValueError('Hermes v96 only')
    n=struct.unpack_from('<I',data,40)[0]
    if struct.unpack_from('<I',data,32)[0]!=len(data) or n>(len(data)-128)//16:raise ValueError('invalid header')
    counts=collections.Counter(); errors=[]; records=[]
    for i in range(n):
        a,c,d,e=struct.unpack_from('<4I',data,128+16*i)
        start,size,info,flags=a&0x1ffffff,c&0x7fff,d&0x1ffffff,e>>24
        if flags&32:
            ext=(a&0xffff)|((d&0xffff)<<16)
            if ext+31>len(data):errors.append([i,'extended_header']);continue
            start,_,size,*_=struct.unpack_from('<7I',data,ext)
            info=ext+31;flags=data[ext+30]
        if not size or start<128+16*n or start+size>len(data):errors.append([i,'code_bounds']);continue
        ins={};p=start;end=start+size
        while p<end:
            op=data[p]
            if op>=len(FORMATS) or p+1+FORMATS[op].size>end:break
            q=FORMATS[op];nxt=p+1+q.size-start;ins[p-start]=(op,q.unpack_from(data,p+1),nxt);p=start+nxt
        if p!=end:errors.append([i,'decode']);continue
        counts['functions']+=1;leaders={0};edges={};handlers=[]
        for off,(op,v,nxt) in ins.items():
            if op in JUMPS:
                ts=[off+v[0]]
                if op not in (142,143,150,151) and nxt<size:ts.append(nxt)
            elif op==133:
                _,rel,default,lo,hi=v;tab=(start+off+rel+3)&~3;num=hi-lo+1
                if not 0<num<=100000 or tab<0 or tab+4*num>len(data):errors.append([i,off,'switch_bounds']);ts=[]
                else:ts=[off+default]+[off+x[0] for x in struct.iter_unpack('<i',data[tab:tab+4*num])]
            elif op in (0,92,95,136):ts=[]
            else:ts=[nxt] if nxt<size else []
            if op in JUMPS or op in (0,92,95,133,136):
                leaders.update(t for t in ts if t in ins)
                if nxt<size:leaders.add(nxt)
            edges[off]=set(t for t in ts if t in ins)
        if flags&8:
            counts['handler_functions']+=1;pos=(info+3)&~3
            if pos+4>len(data):errors.append([i,'handler_header']);continue
            num=struct.unpack_from('<I',data,pos)[0];pos+=4
            if not 0<num<=100000 or pos+12*num>len(data):errors.append([i,'handler_bounds']);continue
            for k in range(num):
                lo,hi,t=struct.unpack_from('<III',data,pos+12*k)
                counts['handler_records']+=1
                if lo not in ins or hi not in ins and hi!=size or not lo<hi or t not in ins:
                    errors.append([i,k,'handler_range',lo,hi,t]);continue
                counts['valid_handler_records']+=1
                if ins[t][0]==93:counts['catch_opcode_targets']+=1
                handlers.append((lo,hi,t));leaders.update((lo,t))
                if hi<size:leaders.add(hi)
        def reached(graph):
            seen=set();stack=[0]
            while stack:
                off=stack.pop()
                if off in seen:continue
                seen.add(off);stack.extend(graph[off]-seen)
            return seen
        before=reached(edges)
        # Conservative overapproximation: every instruction in protected range
        # may throw, regardless of actual opcode throw behaviour.
        for lo,hi,t in handlers:
            for off in ins:
                if lo<=off<hi:edges[off].add(t)
        after=reached(edges)
        counts['normal_unreached']+=len(ins)-len(before)
        counts['exception_aware_unreached']+=len(ins)-len(after)
        counts['exception_edge_recovered']+=len(after-before)
        writes=local_writes(ins,leaders)
        counts['local_constant_writes']+=len(writes)
        counts['nonadjacent_constant_writes']+=sum(not w['adjacent'] for w in writes)
        counts['fresh_object_constant_writes']+=sum(w['object_origin'] is not None for w in writes)
        gs=collections.Counter(w['object_origin'] for w in writes if w['object_origin'] is not None)
        counts['fresh_objects_with_multiple_constant_writes']+=sum(v>=2 for v in gs.values())
        if handlers or writes:records.append(dict(function=i,handlers=[list(x) for x in handlers],writes=writes))
    return dict(sha256=hashlib.sha256(data).hexdigest(),counts=dict(counts),errors=errors,records=records)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('bundle',type=Path);p.add_argument('--summary',action='store_true');a=p.parse_args()
    if a.bundle.stat().st_size>256*1024*1024:p.error('bundle too large')
    r=audit(a.bundle.read_bytes())
    if a.summary:del r['records']
    print(json.dumps(r,indent=2));raise SystemExit(bool(r['errors']))
